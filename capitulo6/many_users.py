users = {
    'ekenway': {
        'first': 'edward',
        'last': 'kenway',
        'location': 'nassau'
        },

    'sbonnet': {
        'first': 'stede',
        'last': 'bonnet',
        'location': 'kingston'
        }
    }
for username, user_info in users.items():
    print(f'\nUsername: {username}')
    full_name = f"{user_info['first']} {user_info['last']}"
    location = user_info['location']
    print(f'{full_name.title()} fez uma viagem para')
    print(f'\t{location.title()}')
