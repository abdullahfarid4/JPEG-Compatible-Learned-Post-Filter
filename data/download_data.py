"""Download DIV2K (train+valid HR) and Kodak into data/.
"""
import argparse
import os
import urllib.request
import zipfile

DIV2K = {
    "DIV2K_train_HR": "http://data.vision.ee.ethz.ch/cvl/DIV2K/DIV2K_train_HR.zip",
    "DIV2K_valid_HR": "http://data.vision.ee.ethz.ch/cvl/DIV2K/DIV2K_valid_HR.zip",
}
KODAK = "http://r0k.us/graphics/kodak/kodak/kodim{:02d}.png"


def fetch(url, dst):
    if os.path.exists(dst):
        print("exists:", dst)
        return
    print("downloading", url)
    urllib.request.urlretrieve(url, dst)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="data")
    ap.add_argument("--only", choices=["div2k", "kodak"], default=None)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    if a.only in (None, "kodak"):
        kd = os.path.join(a.out, "Kodak")
        os.makedirs(kd, exist_ok=True)
        for i in range(1, 25):
            fetch(KODAK.format(i), os.path.join(kd, f"kodim{i:02d}.png"))
    if a.only in (None, "div2k"):
        for name, url in DIV2K.items():
            z = os.path.join(a.out, name + ".zip")
            fetch(url, z)
            if not os.path.isdir(os.path.join(a.out, name)):
                with zipfile.ZipFile(z) as f:
                    f.extractall(a.out)
    print("done")


if __name__ == "__main__":
    main()
