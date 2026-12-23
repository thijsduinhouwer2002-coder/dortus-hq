import { crc32, deflateRawSync, inflateSync } from "node:zlib";
import { expect, test } from "vitest";
import { readPsd, toPicture, writePng } from "./picture";
import { openZip } from "./zip";

const u16 = (v: number) => [v >> 8, v & 255];
const u32 = (v: number) => [...u16(v >>> 16), ...u16(v & 65535)];

/** Drie bij twee punten: rood, groen en blauw, daaronder driemaal hetzelfde grijs. */
const CHANNELS = [[255, 0, 0, 9, 9, 9], [0, 255, 0, 9, 9, 9], [0, 0, 255, 9, 9, 9]];
const psd = (compressed: boolean) => {
  const rows = CHANNELS.flatMap((c) => [[2, ...c.slice(0, 3)], [254, 9]]);
  const picture = compressed ? [...u16(1), ...rows.flatMap((r) => u16(r.length)), ...rows.flat()] : [...u16(0), ...CHANNELS.flat()];
  return Uint8Array.from([0x38, 0x42, 0x50, 0x53, 0, 1, 0, 0, 0, 0, 0, 0, ...u16(3), ...u32(2), ...u32(3), ...u16(8), ...u16(3), ...u32(0), ...u32(0), ...u32(0), ...picture]);
};
const PIXELS = [255, 0, 0, 255, 0, 255, 0, 255, 0, 0, 255, 255, ...Array(3).fill([9, 9, 9, 255]).flat()];

test.each([false, true])("leest het plaatje uit een PSD, ingepakt: %s", async (compressed) => {
  expect([...readPsd(psd(compressed)).pixels]).toEqual(PIXELS);
  expect((await toPicture(psd(compressed)))!.mime).toBe("image/png");
});

test("schrijft een goede PNG", async () => {
  const png = Buffer.from(await writePng(3, 2, PIXELS));
  expect(png.readUInt32BE(16)).toBe(3);
  const size = png.readUInt32BE(33);
  expect(png.readUInt32BE(41 + size)).toBe(crc32(png.subarray(37, 41 + size)));
  expect([...inflateSync(png.subarray(41, 41 + size))]).toEqual([0, ...PIXELS.slice(0, 12), 0, ...PIXELS.slice(12)]);
});

test("onbekende plaatjes geven niets terug", async () => {
  expect(await toPicture(Uint8Array.of(1, 2, 3))).toBeUndefined();
});

test("haalt een bestand uit een zip", async () => {
  const body = Buffer.from("hallo hallo hallo"), packed = deflateRawSync(body), name = Buffer.from("map/a.unitypackage");
  const local = Buffer.alloc(30), central = Buffer.alloc(46), end = Buffer.alloc(22);
  local.writeUInt32LE(0x04034b50); local.writeUInt16LE(8, 8); local.writeUInt16LE(name.length, 26);
  central.writeUInt32LE(0x02014b50); central.writeUInt16LE(8, 10); central.writeUInt32LE(packed.length, 20); central.writeUInt16LE(name.length, 28);
  end.writeUInt32LE(0x06054b50); end.writeUInt16LE(1, 10); end.writeUInt32LE(30 + name.length + packed.length, 16);
  const zip = new Uint8Array(Buffer.concat([local, name, packed, central, name, end]));
  const [found] = await openZip(zip, (n) => n.endsWith(".unitypackage"));
  expect(found!.name).toBe("map/a.unitypackage");
  expect(Buffer.from(found!.data).toString()).toBe("hallo hallo hallo");
  await expect(openZip(zip.slice(0, 40), () => true)).rejects.toThrow("damaged");
});
