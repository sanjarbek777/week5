def add_player(players, scores, new_player, new_score):
    players.append(new_player)
    scores.append(new_score)


def remove_player(players, scores, player_to_remove):
    if player_to_remove in players:
        index = players.index(player_to_remove)
        players.pop(index)
        scores.pop(index)
        return True
    else:
        return False


def get_top_players(players, scores, count):

    temp_players = players[:]
    temp_scores = scores[:]
    top_players = []

    for _ in range(count):
        if not temp_scores:
            break  # No more players
        highest_score = temp_scores[0]
        highest_index = 0
        for i in range(1, len(temp_scores)):
            if temp_scores[i] > highest_score:
                highest_score = temp_scores[i]
                highest_index = i

        # Add the player with the highest score to the top list
        top_players.append(temp_players[highest_index])

        # Remove from temp lists so next iteration finds the next highest
        temp_players.pop(highest_index)
        temp_scores.pop(highest_index)

    return top_players


def manage_leaderboard(initial_players, initial_scores, new_player_data, player_to_remove, top_count):
    players_copy = initial_players[:]
    scores_copy = initial_scores[:]

    # Add the new player
    add_player(players_copy, scores_copy, new_player_data[0], new_player_data[1])

    # Remove the specified player
    remove_player(players_copy, scores_copy, player_to_remove)

    # Get the top players
    top_players = get_top_players(players_copy, scores_copy, top_count)

    return players_copy, top_players



players = ["ACE", "BAM", "CID", "DAZ", "EGG"]
scores = [8800, 7500, 9200, 8100, 7900]
new_player = ["FIN", 9300]
remove_name = "BAM"
count = 3

final_players, top_list = manage_leaderboard(players, scores, new_player, remove_name, count)
print("Final Players:", final_players)
print("Top List:", top_list)

