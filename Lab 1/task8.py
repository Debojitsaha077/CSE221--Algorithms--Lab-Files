import sys

def solve():
    input_data = sys.stdin.readlines()
    
    if not input_data:
        return

    try:
        n = int(input_data[0].strip())
    except (ValueError, IndexError):
        return

    trains = []

    for i in range(1, n + 1):
        if i >= len(input_data):
            break
            
        line = input_data[i].strip()
        parts = line.split()

        name = parts[0]
        time = parts[-1]
        
        trains.append({
            'line': line,
            'name': name,
            'time': time,
            'index': i
        })

    def sort_key(item):
        name = item['name']
        time = item['time']
        transformed_name = name.swapcase()
        
        return transformed_name 

    trains.sort(key=lambda x: x['time'], reverse=True)
    trains.sort(key=lambda x: x['name'].swapcase())

    for t in trains:
        print(t['line'])
        
if __name__ == '__main__':
    solve()