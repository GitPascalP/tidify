# Tidify

Toolbox for interfacing tidal and spotify account to transfer and sync user libraries

## Setup

Create Spotify API credentials:

1. Create an App on the Spotify Developer Dashboard: https://developer.spotify.com/dashboard
2. Open Dashboard and copy the client id, client secret and redirect URI as environment variable in the terminal the script will be executed. The redirect URI can be set to http://127.0.0.1:9090

    ```
    export SPOTIPY_CLIENT_ID=client-id
    export SPOTIPY_CLIENT_SECRET=client-secret
    export SPOTIPY_REDIRECT_URI=redirect-uri  
    ```

## Backend

### Transfer Spotify Data to Tidal

- Run the spotify_to_tidal.py file in youre terminal
- Use the --interactive flag to decide for each playlist if it should be transfered

## Frontend

TODO
