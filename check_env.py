import os
import sys

def parse_env(filepath):
    keys = set()
    with open(filepath, 'r') as f:
        for line in f:
            if '=' in line:
                keys.add(line.split('=')[0].strip())
    return keys

def main():
    template = parse_env('.env.example')
    actual = parse_env('.env')
    missing = template - actual
    if missing:
        print(f'Missing required environment variables: {missing}')
        sys.exit(1)
    print('All required environment variables are present.')

if __name__ == '__main__':
    main()

