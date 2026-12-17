import argparse, collections, hashlib, pathlib
def file_hash(path, chunk=65536):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        while True:
            data=f.read(chunk)
            if not data: break
            h.update(data)
    return h.hexdigest()
def find_duplicates(root):
    by_size=collections.defaultdict(list)
    for p in pathlib.Path(root).rglob("*"):
        if p.is_file(): by_size[p.stat().st_size].append(p)
    groups=[]
    for size,paths in by_size.items():
        if len(paths)<2: continue
        by_hash=collections.defaultdict(list)
        for p in paths: by_hash[file_hash(p)].append(p)
        for digest,ps in by_hash.items():
            if len(ps)>1: groups.append((digest,size,sorted(map(str,ps))))
    return sorted(groups)
def main(argv=None):
    p=argparse.ArgumentParser(description="Find duplicate files"); p.add_argument("root")
    a=p.parse_args(argv)
    for digest,size,paths in find_duplicates(a.root):
        print(f"{size} bytes x{len(paths)} ({digest[:12]}...) reclaimable {size*(len(paths)-1)}")
        for path in paths: print(" ",path)
    return 0
if __name__=="__main__": raise SystemExit(main())
