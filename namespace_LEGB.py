#formatter.py
mode = 'raw'

def set_mode(new_mode):
    global mode
    mode = new_mode

def format_data(val):
    prefix = '>>'
    def apply():
        # Step 1
        return f'{prefix} [{mode}] {val}' 
    return apply()

print(f'formatter loaded as {__name__}')

if __name__ == '__main__':
    set_mode('isolated')
    print(format_data('test_val'))

# app.py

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

