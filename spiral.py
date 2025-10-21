import math

def create_spiral_path(size, start_corner, clockwise):
    """Generate coordinates for spiral traversal."""
    path = []
    visited = [[False] * size for _ in range(size)]
    
    # Define direction vectors for each corner and rotation
    # [right, down, left, up] for clockwise
    # [down, right, up, left] for clockwise from top-left
    
    if start_corner == 1:  # Top-left
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)] if clockwise else [(1, 0), (0, 1), (-1, 0), (0, -1)]
        r, c = 0, 0
    elif start_corner == 2:  # Top-right
        directions = [(1, 0), (0, -1), (-1, 0), (0, 1)] if clockwise else [(0, -1), (1, 0), (0, 1), (-1, 0)]
        r, c = 0, size - 1
    elif start_corner == 3:  # Bottom-right
        directions = [(0, -1), (-1, 0), (0, 1), (1, 0)] if clockwise else [(-1, 0), (0, -1), (1, 0), (0, 1)]
        r, c = size - 1, size - 1
    else:  # Bottom-left (4)
        directions = [(-1, 0), (0, 1), (1, 0), (0, -1)] if clockwise else [(0, 1), (-1, 0), (0, -1), (1, 0)]
        r, c = size - 1, 0
    
    dir_idx = 0
    path.append((r, c))
    visited[r][c] = True
    
    while len(path) < size * size:
        dr, dc = directions[dir_idx]
        nr, nc = r + dr, c + dc
        
        # Check if we need to turn
        if nr < 0 or nr >= size or nc < 0 or nc >= size or visited[nr][nc]:
            dir_idx = (dir_idx + 1) % 4
            dr, dc = directions[dir_idx]
            nr, nc = r + dr, c + dc
        
        r, c = nr, nc
        path.append((r, c))
        visited[r][c] = True
    
    return path


def encrypt_spiral(plaintext, key):
    """Encrypt using spiral transposition cipher."""
    if not (11 <= key <= 42):
        raise ValueError("Key must be between 11 and 42")
    
    start_corner = key // 10
    direction = key % 10
    clockwise = (direction == 1)
    
    # Remove spaces and convert to uppercase
    text = plaintext.replace(" ", "").upper()
    
    # Calculate grid size (next perfect square)
    size = math.ceil(math.sqrt(len(text)))
    
    # Pad with X if needed
    padding = size * size - len(text)
    text += 'X' * padding
    
    # Fill grid normally (row by row)
    grid = []
    for i in range(size):
        row = list(text[i * size:(i + 1) * size])
        grid.append(row)
    
    # Generate spiral path
    path = create_spiral_path(size, start_corner, clockwise)
    
    # Read characters following the spiral path
    ciphertext = ""
    for r, c in path:
        ciphertext += grid[r][c]
    
    return ciphertext


def decrypt_spiral(ciphertext, key):
    """Decrypt spiral transposition cipher."""
    if not (11 <= key <= 42):
        raise ValueError("Key must be between 11 and 42")
    
    start_corner = key // 10
    direction = key % 10
    clockwise = (direction == 1)
    
    # Calculate grid size
    size = math.ceil(math.sqrt(len(ciphertext)))
    
    # Generate spiral path
    path = create_spiral_path(size, start_corner, clockwise)
    
    # Create empty grid
    grid = [['' for _ in range(size)] for _ in range(size)]
    
    # Fill grid following spiral path with ciphertext
    for idx, (r, c) in enumerate(path):
        grid[r][c] = ciphertext[idx]
    
    # Read grid row by row
    plaintext = ""
    for row in grid:
        plaintext += ''.join(row)
    
    return plaintext.rstrip('X')


# Example usage
if __name__ == "__main__":
    print("="*60)
    print("      SPIRAL TRANSPOSITION CIPHER")
    print("="*60)
    
    while True:
        print("\nWhat would you like to do?")
        print("1. Encrypt a message")
        print("2. Decrypt a message")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '3':
            print("\nGoodbye!")
            break
        
        if choice not in ['1', '2']:
            print("Invalid choice. Please enter 1, 2, or 3.")
            continue
        
        # Get the message
        if choice == '1':
            message = input("\nEnter message to encrypt: ").strip()
        else:
            message = input("\nEnter message to decrypt: ").strip()
        
        if not message:
            print("Message cannot be empty!")
            continue
        
        # Get the key
        print("\nKey format: Two digits (11-42)")
        print("  First digit - Starting corner:")
        print("    1 = top-left")
        print("    2 = top-right")
        print("    3 = bottom-right")
        print("    4 = bottom-left")
        print("  Second digit - Direction:")
        print("    1 = clockwise")
        print("    2 = counter-clockwise")
        print("  Examples: 11, 22, 31, 42")
        
        try:
            key = int(input("\nEnter key: ").strip())
            if not (11 <= key <= 42) or key % 10 not in [1, 2]:
                print("Invalid key! Must be between 11-42 with last digit 1 or 2.")
                continue
        except ValueError:
            print("Invalid input! Key must be a number.")
            continue
        
        # Process the message
        try:
            if choice == '1':
                result = encrypt_spiral(message, key)
                print(f"\n✓ Encrypted message: {result}")
            else:
                result = decrypt_spiral(message, key)
                print(f"\n✓ Decrypted message: {result}")
        except Exception as e:
            print(f"\nError: {e}")
        
        print("\n" + "-"*60)