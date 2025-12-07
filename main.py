class Cryptage:
    def CryptTranspo(mot, cle, caractere_padding='X'):
        """
        Chiffre un texte par transposition
        mot = une phrase ou un mot
        cle = une liste de nombres (ex: [2, 4, 1, 3])
        caractere_padding = caractère pour compléter le dernier bloc
        """
        mot_crypte = ""
        mot_sans_espaces = mot.replace(" ", "")
        taille_bloc = len(cle)
        
        # Compléter le texte pour avoir un multiple de taille_bloc
        reste = len(mot_sans_espaces) % taille_bloc
        if reste != 0:
            mot_sans_espaces += caractere_padding * (taille_bloc - reste)
        
        bloc_finale = []
        
        # Découpage en blocs
        for i in range(0, len(mot_sans_espaces), taille_bloc):
            bloc = mot_sans_espaces[i:i+taille_bloc]
            bloc_finale.append(bloc)
        
        # Transposition selon la clé
        for bloc in bloc_finale:
            for position_cle in cle:
                position = position_cle - 1
                if position < len(bloc):
                    mot_crypte += bloc[position]
        
        return mot_crypte

    @staticmethod
    def inversionCle(cle):
        """
        Inverse une clé de transposition pour le déchiffrement
        cle = une liste de nombres
        Retourne la clé inversée
        """
        cle_inverse = [0] * len(cle)
        for i in range(len(cle)):
            cle_inverse[cle[i] - 1] = i + 1
        return cle_inverse

    @staticmethod
    def DecryptTranspo(mot_crypte, cle, retirer_padding=True, caractere_padding='X'):
        """
        Déchiffre un texte chiffré par transposition
        """
        cle_inverse = Cryptage.inversionCle(cle)
        texte_decrypte = Cryptage.CryptTranspo(mot_crypte, cle_inverse, caractere_padding)
        
        # Retirer le padding à la fin
        if retirer_padding:
            texte_decrypte = texte_decrypte.rstrip(caractere_padding)
        
        return texte_decrypte


# Exemple d'utilisation
if __name__ == "__main__":
    cle = [2, 4, 1, 3]
    
    texte = "BONJOUR"
    print(f"Texte original : {texte}")
    
    texte_crypte = Cryptage.CryptTranspo(texte, cle)
    print(f"Texte crypté : {texte_crypte}")
    
    texte_decrypte = Cryptage.DecryptTranspo(texte_crypte, cle)
    print(f"Texte décrypté : {texte_decrypte}")
