import re



pattern = re.compile(
    r'\(?\s*'                                   
    r'(.+?)\(?'                                    
    r'(?:,\s*|\s+)?'                             
    r'(\d{4})?b?\s?'                                
    r'(?:[,:]?\s*)?'                             
    r'(pp?\.\s?\d+(?:-\d+)?|\d+(?:-\d+)?)?'     
    r'\)?\s*$',                                  
    re.IGNORECASE
)

def extrai_autor_ano_pagina(ref: str):
    match = pattern.search(ref)
    if match:
        autor = match.group(1).strip()
        ano = match.group(2) if match.group(2) else "None"
        pagina = match.group(3) if match.group(3) else "None"
        return autor, ano, pagina