"""Compact managed-object handles in an AGS 3.6.3 save made by Cart Life.

AGS 3.6.3.17 never reuses a disposed script object's handle slot, so a long
session saves live Strings with handles in the tens of millions. Restoring such
a save makes the engine allocate a slot table that large and abort with
"Out of memory". This tool renumbers those handles to unused low values and
updates the single script-data reference to each one. Nothing else changes.

Usage: python repair_save_handles.py <agssave.NNN> [output]
Without an output path it writes <save>.repaired next to the input.
"""
import struct
import sys
import zlib

HEADER_FMT = "<6I"   # header size, compression flag, version, packed, unpacked, reserved
HEADER_SIZE = struct.calcsize(HEADER_FMT)
HIGH_HANDLE = 1_000_000  # well above any handle a normal session keeps alive


def read_components(data):
    start = data.index(b"<Components>") + len(b"<Components>")
    comps = []
    pos = start
    while data[pos:pos + 2] != b"</":
        end_name = data.index(b">", pos)
        name = data[pos + 1:end_name].decode()
        hdr = list(struct.unpack_from(HEADER_FMT, data, end_name + 1))
        body_start = end_name + 1 + HEADER_SIZE
        packed = data[body_start:body_start + hdr[3]]
        close = ("</%s>" % name).encode()
        close_at = body_start + hdr[3]
        if data[close_at:close_at + len(close)] != close:
            raise ValueError("unexpected layout after component %s" % name)
        comps.append({"name": name, "hdr": hdr, "packed": packed,
                      "raw": zlib.decompress(packed) if hdr[1] == 1 else packed})
        pos = close_at + len(close)
    return data[:start], comps, data[pos:]


def pool_handles(pool):
    count = struct.unpack_from("<I", pool, 8)[0]
    pos = 12
    entries = []
    for _ in range(count):
        handle = struct.unpack_from("<I", pool, pos)[0]
        name_end = pool.index(b"\0", pos + 4)
        size = struct.unpack_from("<I", pool, name_end + 1)[0]
        entries.append((pos, handle, pool[pos + 4:name_end].decode()))
        pos = name_end + 5 + size + 4
    if pos != len(pool):
        raise ValueError("managed pool did not parse cleanly")
    return entries


def main():
    src = sys.argv[1]
    dst = sys.argv[2] if len(sys.argv) > 2 else src + ".repaired"
    data = open(src, "rb").read()
    head, comps, tail = read_components(data)
    by_name = {c["name"]: c for c in comps}
    pool = bytearray(by_name["Managed Pool"]["raw"])
    scripts = bytearray(by_name["Script Modules"]["raw"])

    entries = pool_handles(pool)
    used = {h for _, h, _ in entries}
    high = [(p, h, t) for p, h, t in entries if h >= HIGH_HANDLE]
    if not high:
        print("No oversized handles found; save left unchanged.")
        return
    free_ids = (i for i in range(1, HIGH_HANDLE) if i not in used)
    for pos, old, kind in high:
        new = next(free_ids)
        old_b, new_b = struct.pack("<I", old), struct.pack("<I", new)
        hits = scripts.count(old_b)
        if hits != 1:
            raise SystemExit("handle %d (%s) has %d script references; not repairing" % (old, kind, hits))
        scripts[scripts.index(old_b):scripts.index(old_b) + 4] = new_b
        struct.pack_into("<I", pool, pos, new)
        print("handle %d -> %d (%s)" % (old, new, kind))

    by_name["Managed Pool"]["raw"] = bytes(pool)
    by_name["Script Modules"]["raw"] = bytes(scripts)
    out = bytearray(head)
    for c in comps:
        if c["name"] in ("Managed Pool", "Script Modules"):
            c["packed"] = zlib.compress(c["raw"])
            c["hdr"][3], c["hdr"][4] = len(c["packed"]), len(c["raw"])
        out += ("<%s>" % c["name"]).encode() + struct.pack(HEADER_FMT, *c["hdr"])
        out += c["packed"] + ("</%s>" % c["name"]).encode()
    out += tail
    open(dst, "wb").write(out)
    print("Wrote", dst)


if __name__ == "__main__":
    main()
