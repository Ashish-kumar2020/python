tokens = ["Python", "AI", "Machine", "Learning", "AI", "Python"]


token_count = {}
lower_token = []
def token_process():
    for token in tokens:
        token_count[token] = token_count.get(token, 0) + 1
    return token_count


def remove_duplicate():
    unique_list = list(dict.fromkeys(tokens))
    return unique_list

def tokens_toLowercase():
    for token in tokens:
        lower_token.append(token.lower())
    return lower_token


print(token_process())
print(remove_duplicate())
print(tokens_toLowercase())