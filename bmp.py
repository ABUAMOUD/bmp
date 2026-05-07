def start_hiding_process(source_file, secret_text, output_name):
   
    bits_list = []
    for char in secret_text:
        bits_list.append(format(ord(char), '08b'))
    
    full_bit_stream = "".join(bits_list) + '00000000'

    
    try:
        with open(source_file, 'rb') as my_file:
            all_content = bytearray(my_file.read())
            
        file_header = all_content[:54]  
        image_pixels = all_content[54:] 
        
        modified_pixels = bytearray()
        counter = 0
        
        for p in image_pixels:
            if counter < len(full_bit_stream):
                
                temp_val = (p & 254) | int(full_bit_stream[counter])
                modified_pixels.append(temp_val)
                counter += 1
            else:
                modified_pixels.append(p)
        
        
        with open(output_name, 'wb') as result_file:
            result_file.write(file_header + modified_pixels)
            
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        print("Done  Your secret is now safe inside the image.")
        print(f"Saved as: {output_name}")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        
    except FileNotFoundError:
        print("  Error: Make sure the image file exists in the folder!")


original = 'bmp.bmp'
msg = ' A star fell from my eyes; I used to bet on its light ' 
output = 'protected_image.bmp'

start_hiding_process(original, msg, output)