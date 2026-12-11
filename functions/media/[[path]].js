// Preview branches only: the *.pages.dev host answers a Range request with 200 and the whole
// file. Safari on an iPhone plays a video only from a 206 answer, so this function serves the
// requested byte range. positronic.ro needs none of it: its zone cache answers 206 already.
// This file lives on the launch-preview and launch-notes branches, which never merge to main.

function parseRange(header, size) {
  const m = /^bytes=(\d*)-(\d*)$/.exec(header.trim());
  if (!m || (m[1] === '' && m[2] === '')) return null;
  if (m[1] === '') {
    const suffix = Number(m[2]);
    return { start: Math.max(0, size - suffix), end: size - 1 };
  }
  const start = Number(m[1]);
  const end = m[2] === '' ? size - 1 : Math.min(Number(m[2]), size - 1);
  return { start, end };
}

export async function onRequestGet({ request, env }) {
  const asset = await env.ASSETS.fetch(request.url);
  const rangeHeader = request.headers.get('Range');
  const headers = new Headers(asset.headers);
  headers.set('Accept-Ranges', 'bytes');
  if (asset.status !== 200 || !rangeHeader) {
    return new Response(asset.body, { status: asset.status, headers });
  }
  const body = await asset.arrayBuffer();
  const size = body.byteLength;
  const range = parseRange(rangeHeader, size);
  if (!range) return new Response(body, { status: 200, headers });
  if (range.start > range.end || range.start >= size) {
    return new Response(null, { status: 416, headers: { 'Content-Range': `bytes */${size}` } });
  }
  headers.set('Content-Range', `bytes ${range.start}-${range.end}/${size}`);
  headers.set('Content-Length', String(range.end - range.start + 1));
  return new Response(body.slice(range.start, range.end + 1), { status: 206, headers });
}
