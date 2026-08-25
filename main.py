import csv
from dataclasses import dataclass
import sys


@dataclass
class Discente:
    """Representa um discente da Instituição.

    Atributos:
        matricula (str): Código de identificação do discente.
        nome_completo (str): Nome completo do discente.
        ano_ingresso (int): Ano em que o discente ingressou na instituição.
        periodo_ingresso (int): Período em que o discente ingressou na instituição.
        tipo (str): Tipo de discente (ex: REGULAR, ESPECIAL).
        status (str): Situação atual do discente (ex: ATIVO).
        nivel_ensino (str): Nível de ensino do discente (ex: GRADUACAO).
        nome_curso (str): Nome do curso do discente.
        campus (str): Campus universitário onde o curso é ofertado.
        turno (str): Turno de estudo do discente (ex: Matutino, Vespertino, Noturno).
        modalidade (str): Modalidade de ensino (ex: PRESENCIAL, EAD).
        nome_unidade (str): Nome do departamento ou unidade acadêmica vinculada.
        nome_unidade_gestora (str): Nome do centro ou unidade gestora responsável.
    """

    matricula: str
    nome_completo: str
    ano_ingresso: int
    periodo_ingresso: int
    tipo: str
    status: str
    nivel_ensino: str
    nome_curso: str
    campus: str
    turno: str
    modalidade: str
    nome_unidade: str
    nome_unidade_gestora: str

    def __str__(self):
        return (
            f"Matrícula: {self.matricula}\n"
            f"Nome Completo: {self.nome_completo}\n"
            f"Ano de Ingresso: {self.ano_ingresso}\n"
            f"Período de Ingresso: {self.periodo_ingresso}\n"
            f"Tipo: {self.tipo}\n"
            f"Status: {self.status}\n"
            f"Nível de Ensino: {self.nivel_ensino}\n"
            f"Curso: {self.nome_curso}\n"
            f"Campus: {self.campus}\n"
            f"Turno: {self.turno}\n"
            f"Modalidade: {self.modalidade}\n"
            f"Unidade: {self.nome_unidade}\n"
            f"Unidade Gestora: {self.nome_unidade_gestora}\n"
        )
        


def criar_discentes(nome_arquivo):
    """Lê um arquivo CSV contendo dados de discentes e cria uma lista de objetos Discente.

    Parâmetros:
        nome_arquivo (str): Nome do arquivo CSV (sem extensão) a ser lido.

    Retorna:
        list[Discente]: Lista contendo as instâncias de Discente criadas a partir dos dados lidos.
    """

    discentes = []

    try:
        with open(f"{nome_arquivo}.csv", mode="r", encoding="utf-8") as arquivo:
            leitor = csv.DictReader(arquivo)

            for linha in leitor:
                matricula = linha["matricula"]
                nome_completo = linha["nome_discente"]
                ano_ingresso = int(linha["ano_ingresso"])
                periodo_ingresso = int(linha["periodo_ingresso"])
                tipo = linha["tipo_discente"]
                status = linha["status_discente"]
                nivel_ensino = linha["nivel_ensino"]
                curso = linha["nome_curso"]
                nome_curso, campus, turno = formatar_nome_curso(curso)
                modalidade = linha["modalidade_educacao"]
                nome_unidade = linha["nome_unidade"]
                nome_unidade_gestora = linha["nome_unidade_gestora"]

                discente = Discente(
                    matricula=matricula,
                    nome_completo=nome_completo,
                    ano_ingresso=ano_ingresso,
                    periodo_ingresso=periodo_ingresso,
                    tipo=tipo,
                    status=status,
                    nivel_ensino=nivel_ensino,
                    nome_curso=nome_curso,
                    campus=campus,
                    turno=turno,
                    modalidade=modalidade,
                    nome_unidade=nome_unidade,
                    nome_unidade_gestora=nome_unidade_gestora,
                )
                discentes.append(discente)

        return discentes
    except FileNotFoundError:
        sys.exit(f"O arquivo {nome_arquivo}.csv não foi encontrado.")
    except KeyError:
        sys.exit(f"O arquivo {nome_arquivo}.csv não contém os campos esperados.")


def formatar_nome_curso(nome_curso):
    """Formata o nome do curso extraindo o nome principal, o campus e o turno.

    Parâmetros:
        nome_curso (str): Nome bruto do curso extraído do arquivo CSV.

    Retorna:
        tuple[str, str, str]: Tupla contendo nome do curso, campus e turno do discente na respectiva ordem.
    """
    try:
        curso, informacoes_extra = nome_curso.split("/")
        campus, turno = informacoes_extra.replace(")", "").split("(")

        return curso.strip(), campus.strip(), turno.strip()
    except ValueError:
        return nome_curso, "", ""


def imprimir_discentes(lista_discentes, quantidade=10):
    """Exibe no terminal as informações formatadas dos discentes.

    Parâmetros:
        lista_discentes (list[Discente]): Lista de objetos do tipo Discente a serem impressos.
        quantidade (int, opcional): Número de registros a serem exibidos.
            Se informado 0 (ou um valor negativo), todos os discentes da lista
            serão impressos. Padrão: 10.
    """

    if quantidade < 1:
        quantidade = len(lista_discentes)

    for discente in lista_discentes[:quantidade]:
        print(discente)
        print("-" * 50, "\n")



def exportar_discentes(lista_discentes, nome_arquivo="discentes"):
    """Exporta a lista de discentes para um arquivo no formato TXT.

    Parâmetros:
        lista_discentes (list[Discente]): Lista de objetos Discente a serem salvos.
        nome_arquivo (str, opcional): Nome do arquivo TXT (sem extensão) de destino. O valor padrão é: discentes.
    """
    with open(f"{nome_arquivo}.txt", "w", encoding="utf-8") as arquivo:
        for discente in lista_discentes:
            arquivo.write(str(discente))
            arquivo.write("-" * 50 + "\n")


def main():
    """Função principal responsável por executar o fluxo de leitura, processamento e exportação dos dados."""

    arquivo_discentes = "dis-csv-discentes-de-graduacao-de-2026"
    discentes = criar_discentes(arquivo_discentes)

    imprimir_discentes(discentes)

    exportar_discentes(discentes)


if __name__ == "__main__":
    main()
