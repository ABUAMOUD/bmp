def extract_hidden_info(image_path):
    print(" Scanning image for hidden patterns...")
    
    with open(image_path, 'rb') as f:
        content = f.read()
        
    pixel_data = content[54:] 
    all_bits = ""
    for b in pixel_data:
        
        all_bits += str(b & 1)
        
    
    decoded_message = ""
    for i in range(0, len(all_bits), 8):
        byte_chunk = all_bits[i:i+8]
        char_code = int(byte_chunk, 2)
        
        if char_code == 0: 
            break
        decoded_message += chr(char_code)
        
    print("------------------------------------")
    print(f" Success Found this message: \n>> {decoded_message}")
    print("------------------------------------")

  
extract_hidden_info('protected_image.bmp')