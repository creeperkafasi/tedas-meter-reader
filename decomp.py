#!/usr/bin/env python3
"""
LZ77 Decompressor for files encoded by the Contiki LZ implementation
Based on the C code from lz.c
"""

import sys
import os
import struct

class LZ77Decompressor:
    def __init__(self):
        self.debug = False
        
    def log(self, message):
        if self.debug:
            print(f"[DEBUG] {message}")
    
    def read_var_size(self, data, offset):
        """Read unsigned integer with variable number of bytes"""
        y = 0
        num_bytes = 0
        
        while True:
            if offset >= len(data):
                raise ValueError("Unexpected end of data while reading var size")
                
            b = data[offset]
            offset += 1
            y = (y << 7) | (b & 0x7F)
            num_bytes += 1
            
            if not (b & 0x80):
                break
                
        return y, offset
    
    def decompress(self, compressed_data):
        """
        Decompress LZ77 compressed data
        Returns decompressed bytes
        """
        if len(compressed_data) < 5:  # Minimum: header(4) + marker(1)
            return b""
        
        # Parse header: [original_size_high, original_size_low, compressed_size_high, compressed_size_low]
        original_size = (compressed_data[0] << 8) | compressed_data[1]
        compressed_size = (compressed_data[2] << 8) | compressed_data[3]
        
        self.log(f"Original size: {original_size}, Compressed size: {compressed_size}")
        
        # Get marker symbol
        marker = compressed_data[4]
        self.log(f"Marker byte: 0x{marker:02x}")
        
        # Start decompression
        inpos = 5  # Skip header and marker
        outpos = 0
        output = bytearray(original_size)
        
        try:
            while inpos < len(compressed_data) and outpos < original_size:
                symbol = compressed_data[inpos]
                inpos += 1
                
                if symbol == marker:
                    # Marker byte found
                    if inpos >= len(compressed_data):
                        raise ValueError("Unexpected end of data after marker")
                    
                    if compressed_data[inpos] == 0:
                        # Single occurrence of marker byte
                        output[outpos] = marker
                        outpos += 1
                        inpos += 1
                        self.log(f"Literal marker at output position {outpos-1}")
                    else:
                        # Extract length and offset for back reference
                        length, inpos = self.read_var_size(compressed_data, inpos)
                        offset, inpos = self.read_var_size(compressed_data, inpos)
                        
                        self.log(f"Back reference: length={length}, offset={offset} at output position {outpos}")
                        
                        # Validate the back reference
                        if offset > outpos:
                            raise ValueError(f"Invalid offset {offset} at output position {outpos}")
                        
                        if length == 0:
                            raise ValueError("Zero length back reference")
                            
                        # Copy the referenced data
                        for i in range(length):
                            if outpos >= original_size:
                                break
                            output[outpos] = output[outpos - offset]
                            outpos += 1
                else:
                    # Plain copy
                    output[outpos] = symbol
                    outpos += 1
                    self.log(f"Literal byte 0x{symbol:02x} at output position {outpos-1}")
        
        except Exception as e:
            raise ValueError(f"Decompression error at input position {inpos}, output position {outpos}: {e}")
        
        if outpos != original_size:
            self.log(f"Warning: Expected {original_size} bytes, got {outpos} bytes")
        
        return bytes(output[:outpos])

def main():
    if len(sys.argv) != 3:
        print("LZ77 Decompressor")
        print("Usage: python lz_decompress.py <input_file.lz> <output_file>")
        print("")
        print("This decompressor works with files compressed by the Contiki LZ77 implementation")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2]
    
    if not os.path.exists(input_file):
        print(f"Error: Input file '{input_file}' not found")
        sys.exit(1)
    
    try:
        # Read compressed file
        with open(input_file, 'rb') as f:
            compressed_data = f.read()
        
        if len(compressed_data) < 5:
            print("Error: Input file is too small to be a valid LZ77 compressed file")
            sys.exit(1)
        
        # Decompress
        decompressor = LZ77Decompressor()
        # decompressor.debug = True  # Uncomment for debug output
        
        decompressed_data = decompressor.decompress(compressed_data)
        
        # Write decompressed file
        with open(output_file, 'wb') as f:
            f.write(decompressed_data)
        
        print(f"Successfully decompressed '{input_file}' to '{output_file}'")
        print(f"Original size: {len(decompressed_data)} bytes")
        print(f"Compressed size: {len(compressed_data)} bytes")
        print(f"Compression ratio: {len(compressed_data)/len(decompressed_data)*100:.1f}%")
        
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()