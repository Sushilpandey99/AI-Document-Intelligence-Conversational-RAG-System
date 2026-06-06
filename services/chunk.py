def fixed_chunk(text,size =500):
    return [text[i:i+size] for i in  range (0,len(text),size)]

def overlap_chunk(text,size=500, overlap = 100):
    chunks = []
    start = 0 
    while start < len(text):
            chunks.append(text[start:start+size])
            start += size - overlap

    return chunks
