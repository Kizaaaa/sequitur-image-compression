import sys
from PIL import Image
import numpy as np
import pickle


class SequiturSimple:
    def __init__(self):
        self.rules = {0: []}  # Rule 0 is the start rule
        self.rule_counter = 1
        self.digrams = {}  # Maps digram -> first occurrence position
        self.rule_usage = {}  # Tracks how many times each rule is used
    
    def compress(self, data):
        for symbol in data:
            self.rules[0].append(('T', symbol))
        
        changed = True
        iteration = 0
        max_iterations = 1000  # Limit iterations to prevent infinite loops
        
        while changed and iteration < max_iterations:
            changed = self.find_and_replace_digrams()
            iteration += 1
        
        return self.rules
    
    def find_and_replace_digrams(self):
        digram_count = {}
        
        for rule_id, symbols in self.rules.items():
            for i in range(len(symbols) - 1):
                digram = (symbols[i], symbols[i+1])
                if digram not in digram_count:
                    digram_count[digram] = []
                digram_count[digram].append((rule_id, i))
        
        for digram, occurrences in digram_count.items():
            if len(occurrences) > 1:
                new_rule_id = self.rule_counter
                self.rule_counter += 1
                self.rules[new_rule_id] = [digram[0], digram[1]]
                
                for rule_id, pos in sorted(occurrences, reverse=True):
                    if pos < len(self.rules[rule_id]) - 1:
                        if (self.rules[rule_id][pos] == digram[0] and 
                            self.rules[rule_id][pos + 1] == digram[1]):
                            self.rules[rule_id][pos:pos+2] = [('R', new_rule_id)]
                
                return True 
        
        return False
    
    def decompress(self, grammar):
        if not grammar or 0 not in grammar:
            return []
        
        result = []
        self.expand_rule(grammar, 0, result, set())
        return result
    
    def expand_rule(self, grammar, rule_id, result, visited):
        if rule_id in visited:
            return
        
        if rule_id not in grammar:
            return
        
        visited.add(rule_id)
        
        for symbol_type, value in grammar[rule_id]:
            if symbol_type == 'T':
                result.append(value)
            elif symbol_type == 'R':
                self.expand_rule(grammar, value, result, visited.copy())


def image_to_sequence(image_path):
    img = Image.open(image_path)
    img_array = np.array(img)
    
    metadata = {
        'shape': img_array.shape,
        'dtype': str(img_array.dtype),
        'mode': img.mode
    }
    
    sequence = img_array.flatten().tolist()
    
    return sequence, metadata


def sequence_to_image(sequence, metadata):
    img_array = np.array(sequence, dtype=metadata['dtype'])
    img_array = img_array.reshape(metadata['shape'])
    img = Image.fromarray(img_array, mode=metadata['mode'])
    return img


def compress_image(image_path, output_path):
    sequence, metadata = image_to_sequence(image_path)
    
    sequitur = SequiturSimple()
    grammar = sequitur.compress(sequence)

    compressed_data = {
        'grammar': grammar,
        'metadata': metadata
    }
    
    with open(output_path, 'wb') as f:
        pickle.dump(compressed_data, f, protocol=pickle.HIGHEST_PROTOCOL)
    
    return compressed_data


def decompress_image(compressed_path, output_path):
    with open(compressed_path, 'rb') as f:
        compressed_data = pickle.load(f)
    
    grammar = compressed_data['grammar']
    metadata = compressed_data['metadata']
    
    sequitur = SequiturSimple()
    sequence = sequitur.decompress(grammar)
    
    img = sequence_to_image(sequence, metadata)
    img.save(output_path)
    
    return img


def get_file_size(filepath):
    import os
    return os.path.getsize(filepath)


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <image_path>")
        print("Example: python main.py input.png")
        return
    
    image_path = sys.argv[1]
    compressed_path = "compressed.seq"
    decompressed_path = "decompressed.png"
    
    try:
        # Compress
        compress_image(image_path, compressed_path)
        
        # Get file sizes
        original_size = get_file_size(image_path)
        compressed_size = get_file_size(compressed_path)
        compression_ratio = (compressed_size / original_size) * 100
        
        print("\n" + "="*50)
        print("COMPRESSION RESULTS")
        print("="*50)
        print(f"Original file size:    {original_size:,} bytes ({original_size/1024:.2f} KB)")
        print(f"Compressed file size:  {compressed_size:,} bytes ({compressed_size/1024:.2f} KB)")
        print(f"Compression ratio:     {compression_ratio:.2f}%")
        print(f"Space saved:           {original_size - compressed_size:,} bytes ({(original_size - compressed_size)/1024:.2f} KB)")
        print("="*50)
        
        # Decompress to verify
        print("\nVerifying compression by decompressing...")
        decompress_image(compressed_path, decompressed_path)
        print(f"\nVerification complete! Check '{decompressed_path}' to see the reconstructed image.")
        
    except FileNotFoundError:
        print(f"Error: Image file '{image_path}' not found.")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
