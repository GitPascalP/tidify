import argparse
import logging

from connectors.spotify_connector import SpotifyConnector
from connectors.tidal_connector import TidalConnector
from utilities.setup_logger import setup_logger

setup_logger(log_level="INFO")
logger = logging.getLogger(__name__)


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Convert youre spotify playlists, favorite songs and albums to tidal"
    )

    parser.add_argument(
        "-i", "--interactive", action="store_true", help="Ask for user permission before creating everyplaylist"
    )
    parser.add_argument(
        "-s", "--suffix", default="", help="Add a suffix to the playlist name (optional flag)"
    )
    parser.add_argument(
        "--debug", action="store_true", help="Enable debug output (optional flag)"
    )

    return parser.parse_args()


def main() -> None:
    args = parse_arguments()

    spotify_connector = SpotifyConnector()
    tidal_connector = TidalConnector()

    tidal_connector.login()
    spotify_connector.login()

    spotify_playlists = spotify_connector.get_playlists()

    for key, tracks in spotify_playlists.items():
        if args.interactive:
            user_input = input(f"Do you want to transfer the playlist {key} to Tidal? (y/n): ")
            if user_input.lower() == "y":
                tidal_connector.create_playlist(f"{key}-{args.suffix}", tracks)
            else:
                logger.info(f"Skipping playlist {key}")
        else:
            tidal_connector.create_playlist(f"{key}-{args.suffix}", tracks)
            
    #tidal_connector.get_playlists()
    #spotify_connector.get_playlists()

    # TODO
    # create interface / main class for
    # match input playlist with given playlists
    # control from where to where the playlist should be transfered

    # TODO add find song to connector classes and create playlist func
    # TODO later: create code to read metedata and get all stats about user


if __name__ == "__main__":
    main()
