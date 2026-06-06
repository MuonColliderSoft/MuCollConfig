import os
from Gaudi.Configuration import *
from k4FWCore.parseArgs import parser
from Common.argutils import add_argument_once

def get_reco_args():
    """
    Parse command line arguments for the reconstruction steering.
    """
    # Shared with digi_args; added once so the two can be combined in one job.
    add_argument_once(
        parser,
        "--DD4hepXMLFile",
        help="Compact detector description file",
        type=str,
        default=os.environ.get("k4geo_DIR", "")+"/MuColl/MuColl/compact/MuColl_v1/MuColl_v1.xml",
    )

    parser.add_argument(
        "--DetectorSchema",
        help="Name of the detector schema",
        type=str,
        default="MuColl_v1",
    )

    parser.add_argument(
        "--MatFile",
        help="Material maps file for tracking",
        type=str,
        default=os.environ.get("ACTSTRACKING_DATA", "")+"/k4ActsTracking/data/material-maps.json",
    )

    parser.add_argument(
        "--TGeoFile",
        help="TGeometry file for tracking",
        type=str,
        default=os.environ.get("ACTSTRACKING_DATA", "")+"/k4ActsTracking/data/MuColl_v1.root",
    )

    parser.add_argument(
        "--TGeoDescFile",
        help="TGeometry Subdetector JSON file for tracking",
        type=str,
        default=os.environ.get("ACTSTRACKING_DATA", "")+"/k4ActsTracking/data/MuColl_v1.json",
    )

    parser.add_argument(
        "--doTrackPerf",
        help="Run Performance Analysis on Tracking",
        action="store_true",
        default=False
    )

    parser.add_argument(
        "--TrackingThreads",
        help="Number of threads for tracking",
        type=int,
        default=1,
    )

    return parser.parse_known_args()[0]
