import formatter

mode = 'production'

def run():
    mode = 'staging'
    formatter.set_mode('custom')
    print('Local mode in run():', mode)
    print('Formatter output:', formatter.format_data('user_1'))
    print('Global mode in app.py:', globals()['mode'])


print(f'app starting as {__name__}')
run()