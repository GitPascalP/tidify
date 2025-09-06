import argparse
import logging

from connectors.spotify_connector import SpotifyConnector
from connectors.tidal_connector import TidalConnector
from utilities.setup_logger import setup_logger

setup_logger(log_level="INFO")
logger = logging.getLogger(__name__)


# def parse_arguments():
#     parser = argparse.ArgumentParser(
#         description="Demo script showing common argparse usage"
#     )

#     # Common argument types
#     parser.add_argument(
#         "--input", type=str, required=False, help="Path to the input file"
#     )

#     parser.add_argument(
#         "--count", type=int, default=10, help="Number of items to process (default: 10)"
#     )

#     parser.add_argument(
#         "--mode",
#         type=str,
#         choices=["fast", "slow", "auto"],
#         default="auto",
#         help="Execution mode: 'fast', 'slow', or 'auto'",
#     )

#     # Flag argument (boolean toggle)
#     parser.add_argument(
#         "--verbose", action="store_true", help="Enable verbose output (optional flag)"
#     )

#     return parser.parse_args()


def main() -> None:
    # args = parse_arguments()

    # spotify_connector = SpotifyConnector()
    tidal_connector = TidalConnector()

    tidal_connector.login()
    tidal_connector.get_playlists(limit=5)

    tidal_connector.find_track(tidal_connector.user_data.playlists[0].tracks[0])


# spotify_connector.login()
# spotify_connector.get_playlists()

# TODO
# create interface / main class for
# match input playlist with given playlists
# control from where to where the playlist should be transfered

# TODO add find song to connector classes and create playlist func
# TODO later: create code to read metedata and get all stats about user


if __name__ == "__main__":
    main()
