<?php
/**
 * Sincroniza las últimas publicaciones de Instagram para la galería del sitio ROCA.
 * Pensado para hosting compartido con cPanel (Cron Job cada hora).
 *
 * - Lee el token de ig_token.txt (misma carpeta que este script, FUERA de public_html).
 * - Renueva el token una vez al día (dura 60 días; renovándolo no caduca).
 * - Descarga las últimas publicaciones a public_html/ig/ y genera ig/ig.json.
 * - Si Instagram falla o responde vacío, conserva los datos anteriores.
 *
 * Uso: php /home/USUARIO/roca/ig-sync.php
 */

if (PHP_SAPI !== 'cli') { http_response_code(403); exit("Solo por línea de comandos\n"); }

// ---- Configuración -------------------------------------------------------
$TOKEN_FILE = getenv('IG_TOKEN_FILE') ?: __DIR__ . '/ig_token.txt';
// Carpeta pública donde se guardan ig.json y las imágenes (public_html/ig)
$OUT_DIR    = getenv('IG_OUT_DIR')    ?: dirname(__DIR__) . '/public_html/ig';
$LIMIT      = (int)(getenv('IG_LIMIT') ?: 12);
$API        = rtrim(getenv('IG_API') ?: 'https://graph.instagram.com', '/');
// --------------------------------------------------------------------------

function logmsg($m) { echo '[ig-sync ' . date('Y-m-d H:i:s') . '] ' . $m . "\n"; }

function http_get($url, $timeout = 30) {
    $ch = curl_init($url);
    curl_setopt_array($ch, [
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_FOLLOWLOCATION => true,
        CURLOPT_CONNECTTIMEOUT => 15,
        CURLOPT_TIMEOUT        => $timeout,
        CURLOPT_USERAGENT      => 'roca-ig-sync/1.0',
    ]);
    $body = curl_exec($ch);
    $code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);
    return ($body !== false && $code >= 200 && $code < 300) ? $body : null;
}

if (!is_readable($TOKEN_FILE) || trim(file_get_contents($TOKEN_FILE)) === '') {
    logmsg("No se encontró el token en $TOKEN_FILE");
    exit(1);
}
$token = trim(file_get_contents($TOKEN_FILE));

if (!is_dir($OUT_DIR) && !mkdir($OUT_DIR, 0755, true)) {
    logmsg("No se pudo crear la carpeta $OUT_DIR");
    exit(1);
}

// 1) Renovar el token como máximo una vez al día
if (time() - filemtime($TOKEN_FILE) > 86400 || !file_exists($OUT_DIR . '/.renovado')) {
    $r = http_get("$API/refresh_access_token?grant_type=ig_refresh_token&access_token=" . urlencode($token));
    $j = $r ? json_decode($r, true) : null;
    if (!empty($j['access_token'])) {
        file_put_contents($TOKEN_FILE, $j['access_token'], LOCK_EX);
        @chmod($TOKEN_FILE, 0600);
        $token = $j['access_token'];
        touch($OUT_DIR . '/.renovado');
        logmsg('Token renovado');
    } else {
        logmsg('No se pudo renovar el token (se usa el actual)');
    }
}

// 2) Últimas publicaciones
$fields = 'id,caption,media_type,media_url,thumbnail_url,permalink,timestamp';
$r = http_get("$API/me/media?fields=$fields&limit=$LIMIT&access_token=" . urlencode($token));
$data = $r ? json_decode($r, true) : null;
if (!is_array($data) || !isset($data['data']) || !is_array($data['data'])) {
    logmsg('Error al consultar Instagram; se conservan los datos anteriores');
    exit(1);
}

// 3) Descargar imágenes y armar ig.json
$posts = [];
$keep  = [];
foreach ($data['data'] as $p) {
    $id = preg_replace('/[^0-9A-Za-z_]/', '', (string)($p['id'] ?? ''));
    if ($id === '') continue;
    $isVideo = ($p['media_type'] ?? '') === 'VIDEO';
    $src = $isVideo ? ($p['thumbnail_url'] ?? ($p['media_url'] ?? '')) : ($p['media_url'] ?? '');
    if ($src === '') continue;
    $file = "$id.jpg";
    $path = "$OUT_DIR/$file";
    if (!is_file($path) || filesize($path) === 0) {
        $img = http_get($src, 60);
        if ($img === null) continue;
        file_put_contents("$path.tmp", $img);
        rename("$path.tmp", $path);
    }
    $keep[$file] = true;
    $caption = trim(preg_replace('/\s+/u', ' ', (string)($p['caption'] ?? '')));
    $posts[] = [
        'url'   => $p['permalink'] ?? 'https://www.instagram.com/jjrocaasociados/',
        'img'   => "ig/$file",
        'video' => $isVideo,
        'fecha' => $p['timestamp'] ?? '',
        'alt'   => function_exists('mb_substr') ? mb_substr($caption, 0, 140) : substr($caption, 0, 140),
    ];
}

if (count($posts) === 0) {
    logmsg('Respuesta sin publicaciones; se conservan los datos anteriores');
    exit(1);
}

$json = json_encode($posts, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_PRETTY_PRINT);
file_put_contents("$OUT_DIR/ig.json.tmp", $json . "\n", LOCK_EX);
rename("$OUT_DIR/ig.json.tmp", "$OUT_DIR/ig.json");

// 4) Borrar imágenes que ya no están en el feed
foreach (glob("$OUT_DIR/*.jpg") ?: [] as $old) {
    if (!isset($keep[basename($old)])) @unlink($old);
}

logmsg(count($posts) . ' publicaciones');
