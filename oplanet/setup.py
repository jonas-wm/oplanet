from oakley import *
from .data_loaders import oplanet_path

Message.title("OPLANET", "#")
Message("Welcome! Downloading necessary datasets for oplanet.").par(
f"""
The present script resets the `oplanet` data directory, which is located at: "{cstr(oplanet_path):y}".
You can change this location by setting the environment variable `OPLANET` to a different path,
and running this script again. The datasets will be downloaded from the internet and stored in this directory,
so that they do not get erased when you update the package, and it additionally allows you to access if you need
them for a different project.

If you wish to fully reset the datasets, delete (or move) the directory "{cstr(oplanet_path):y}"
and run this script again. This script will still only overwrite the Nasa Exoplanet Archive
dataset and the inversion files. Filter profiles / cached values retrieved from simbad will be kept.
"""
)


Message.title("Nasa Exoplanet Archive")
from .nsystem import NSystem
NSystem.refresh_db()

Message.print()
Message.title("Inversion Tables")
from .einversion import EInversion
EInversion.download()

Message.print()
Message.title("SVO Filter Profile Service")

from .sfilter import SFilter
for facility in ["2MASS", "WISE", "GAIA", "JWST"]:
    SFilter.download(facility)

