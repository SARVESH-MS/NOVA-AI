class TextChunker:
 def __init__(self,size:int):self._size=size
 def split(self,text:str):return [text[i:i+self._size].strip() for i in range(0,len(text),self._size) if text[i:i+self._size].strip()]
