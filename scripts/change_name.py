# change *_pxd.pxd to *.pxd

import os
from glob import glob
import re

for fname in glob("*_pxd.pxd"):
    fnewname = re.sub("_pxd", "", fname)
    # print fnewname
    print("change {0!s} to {1!s}".format(fname, fnewname))
    os.rename(fname, fnewname)
