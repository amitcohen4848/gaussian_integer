from queries.query import (
    users_with_personal_info,
    tracks_by_users,
    most_used_primes,
    amount_tracks,
    count_tracks_per_playlist)


query_map = {
    1: users_with_personal_info,
    2: tracks_by_users,
    3: amount_tracks,
    4: most_used_primes,
    5: count_tracks_per_playlist
}

