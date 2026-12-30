// The two small rules behind `listen`, kept apart so they can be tested without a server.
export function songOf(path: string): string | null {
  const m = /\/listen\/([a-z0-9]+(?:-[a-z0-9]+)*)\.m3u8$/.exec(path);
  return m && m[1].length <= 80 ? m[1] : null;
}
export function playlist(lengths: number[], links: string[]): string {
  const top = Math.ceil(Math.max(...lengths));
  return ["#EXTM3U", "#EXT-X-VERSION:3", `#EXT-X-TARGETDURATION:${top}`, "#EXT-X-MEDIA-SEQUENCE:0", "#EXT-X-PLAYLIST-TYPE:VOD",
    ...lengths.flatMap((d, i) => [`#EXTINF:${d.toFixed(6)},`, links[i]]), "#EXT-X-ENDLIST", ""].join("\n");
}
