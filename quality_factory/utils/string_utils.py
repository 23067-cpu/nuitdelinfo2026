"""
Utilitaires pour gérér des strings (nettoyage, normalisation, etc.).
"""

class StringUtils:
  
  def equals_ignore_case(str1: str, str2: str) -> bool:
    """Compare deux chaînes de caractères en ignorant la casse."""
    if str1 is None or str2 is None:
      return False
    return str1.lower() == str2.lower()