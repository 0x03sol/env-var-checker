import os
import sys

def parse_env(filepath):
    keys = set()
    with open(filepath, 'r') as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#') and '=' in line:
                keys.add(line.split('=')[0].strip())
    return keys

def main():
    try:
        template = parse_env('.env.example')
        actual = parse_env('.env')
    except FileNotFoundError as e:
        print(f'Error: {e}')
        sys.exit(1)
    missing = template - actual
    if missing:
        print(f'❌ Missing required keys: {missing}')
        sys.exit(1)
    print('✅ All environment variables are properly configured.')

if __name__ == '__main__':
    main()

