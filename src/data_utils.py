import glob, yaml
from collections import Counter

def check_dataset(root):
    names = yaml.safe_load(open(f"{root}/data.yaml"))["names"]
    names = list(names.values()) if isinstance(names, dict) else names
    print("classes:", names)
    for split in ["train", "valid", "test"]:
        imgs = glob.glob(f"{root}/{split}/images/*")
        cnt = Counter()
        for lf in glob.glob(f"{root}/{split}/labels/*.txt"):
            for line in open(lf):
                cnt[int(line.split()[0])] += 1
        print(split, len(imgs), "images", {names[k]: v for k, v in sorted(cnt.items())})
    return names