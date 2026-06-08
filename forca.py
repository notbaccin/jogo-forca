import os
import random
from typing import List, Set

class Boneco:
  
    def __init__(self, dificuldade: str) -> None:
        dificuldade_normalizada = dificuldade.lower().strip()
        if dificuldade_normalizada not in ["facil", "normal", "dificil"]:
            raise ValueError("Dificuldade inválida! Escolha entre 'facil', 'normal' ou 'dificil'.")

        self._dificuldade = dificuldade_normalizada
        self._estado = 0

        if self._dificuldade == "facil":
            self._max_state = 6
            self._passo = 1
        elif self._dificuldade == "normal":
            self._max_state = 6
            self._passo = 1
        else: 
            self._max_state = 6
            self._passo = 2 

        self._estados_visuais = [
            "______\n|    |\n|\n|\n|\n|___", 
            "______\n|    |\n|    O\n|\n|\n|___",
            "______\n|    |\n|    O\n|    |\n|\n|___",
            "______\n|    |\n|    O\n|   /|\n|\n|___",
            "______\n|    |\n|    O\n|   /|\\\n|\n|___",
            "______\n|    |\n|    O\n|   /|\\\n|   /\n|___",
            "______\n|    |\n|    O\n|   /|\\\n|   / \\\n|___"
        ]

    @property
    def estado(self) -> int:
        return self._estado

    @property
    def max_estado(self) -> int:
        return self._max_state

    @property
    def dificuldade(self) -> str:
        return self._dificuldade

    def avancar(self) -> None:
        self._estado = min(self._estado + self._passo, self._max_state)

    def foi_completado(self) -> bool:
        return self._estado >= self._max_state

    def desenhar(self) -> str:
        return self._estados_visuais[self._estado]


class PalavraSecreta:
    """
    Classe responsável por armazenar a palavra secreta e controlar as letras
    descobertas pelo jogador.
    """
    def __init__(self, palavra: str, revelar_primeira_letra: bool = False) -> None:
        palavra_tratada = palavra.strip().upper()

        if not palavra_tratada.replace(" ", "").isalpha():
            raise ValueError("A palavra deve conter apenas letras!")

        self._palavra = palavra_tratada
        self._letras_descobertas: Set[str] = set()

        if not self._palavra:
            raise ValueError("A palavra não pode ser vazia!")

        if revelar_primeira_letra and len(self._palavra) > 0:
            self._letras_descobertas.add(self._palavra[0])

    @property
    def palavra(self) -> str:
        return self._palavra

    def tentar_letra(self, letra: str) -> bool:
        letra_normalizada = letra.strip().upper()
        if letra_normalizada in self._palavra:
            self._letras_descobertas.add(letra_normalizada)
            return True
        return False

    def exibir_progresso(self) -> str:
        resultado = []
        for letra in self._palavra:
            if letra == " ":
                resultado.append(" ")
            elif letra in self._letras_descobertas:
                resultado.append(letra)
            else:
                resultado.append("_")
        return " ".join(resultado)

    def foi_descoberta(self) -> bool:
        letras_unicas_palavra = set(self._palavra.replace(" ", ""))
        return letras_unicas_palavra.issubset(self._letras_descobertas)


class JogoDaForca:
    def __init__(self) -> None:
        self.banco_palavras = {
            "facil": ["PYTHON", "CASA", "BOLA", "GATO", "DOCE"],
            "normal": ["COMPUTADOR", "ENGENHARIA", "DESENVOLVIMENTO", "PROJETO"],
            "dificil": ["XILOFONE", "PRAGMATISMO", "CONCATENAR", "CRIPTOGRAFIA"]
        }
        self.boneco: Boneco = None
        self.palavra_secreta: PalavraSecreta = None
        self.letras_tentadas: Set[str] = set()
        self.mensagem_jogo: str = ""
        self.dificuldade_atual: str = ""

    @staticmethod
    def limpar_tela() -> None:
        if os.name == "nt":
            os.system("cls")
        else:
            os.system("clear")

    def selecionar_dificuldade(self) -> str:
        while True:
            print("Selecione a Dificuldade:")
            print("1 - Facil")
            print("2 - Normal")
            print("3 - Dificil")
            opcao = input("Opção desejada (número ou nome): ").strip().lower()

            if opcao in ["1", "facil"]:
                return "facil"
            elif opcao in ["2", "normal"]:
                return "normal"
            elif opcao in ["3", "dificil"]:
                return "dificil"
            else:
                print("Entrada inválida! Tente novamente.\n")

    def configurar_jogo(self, dificuldade: str) -> None:
        self.dificuldade_atual = dificuldade.lower().strip()

        palavras_disponiveis = self.banco_palavras.get(self.dificuldade_atual, self.banco_palavras["normal"])
        palavra_escolhida = random.choice(palavras_disponiveis)

        self.boneco = Boneco(self.dificuldade_atual)

        revelar = (self.dificuldade_atual == "facil")
        self.palavra_secreta = PalavraSecreta(palavra_escolhida, revelar_primeira_letra=revelar)

        self.letras_tentadas = set()
        if revelar:
            self.letras_tentadas.add(palavra_escolhida[0])

        self.mensagem_jogo = "Bem-vindo ao Jogo da Forca! Boa sorte!"

    def exibir_estado(self) -> None:
        self.limpar_tela()
        print("================ JOGO DA FORCA ================")
        print(f"Dificuldade: {self.dificuldade_atual.upper()}")
        print(f"Mensagem: {self.mensagem_jogo}")
        print("===============================================")
        print(self.boneco.desenhar())
        print("\nPalavra: ", self.palavra_secreta.exibir_progresso())
        print(f"Letras tentadas: {', '.join(sorted(self.letras_tentadas))}")
        print(f"Quantidade de erros atuais: {self.boneco.estado} de {self.boneco.max_estado}")
        print("===============================================")

    def ler_letra(self) -> str:
        while True:
            entrada = input("Digite uma letra: ").strip().upper()

            if len(entrada) != 1:
                print("Erro: Digite apenas um caractere por vez!")
                continue
            if not entrada.isalpha():
                print("Erro: O caractere digitado deve ser uma letra!")
                continue
            if entrada in self.letras_tentadas:
                print("Erro: Você já tentou essa letra! Escolha outra.")
                continue

            return entrada

    def processar_tentativa(self, letra: str) -> None:
        letra_normalizada = letra.upper().strip()
        self.letras_tentadas.add(letra_normalizada)

        acertou = self.palavra_secreta.tentar_letra(letra_normalizada)

        if acertou:
            self.mensagem_jogo = f"Muito bem! A letra '{letra_normalizada}' pertence à palavra."
        else:
            self.boneco.avancar()
            self.mensagem_jogo = f"Que pena! A letra '{letra_normalizada}' NÃO pertence à palavra."

    def jogar(self) -> None:
        dif = self.selecionar_dificuldade()
        self.configurar_jogo(dif)

        while not self.boneco.foi_completado() and not self.palavra_secreta.foi_descoberta():
            self.exibir_estado()
            letra = self.ler_letra()
            self.processar_tentativa(letra)

        self.exibir_estado()
        if self.palavra_secreta.foi_descoberta():
            print("\n PARABÉNS! Você descobriu a palavra e venceu o jogo! \n")
        else:
            print(f"\n FIM DE JOGO! O boneco foi completado. A palavra era: {self.palavra_secreta.palavra} \n")


if __name__ == "__main__":
    jogo = JogoDaForca()
    jogo.jogar()