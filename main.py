
from conta_bancaria import ContaBancaria


from cliente import exibir_dados_pessoais
from transacao import exibir_saldo

if __name__ == "__main__":
    
    minha_conta = ContaBancaria(
        agencia="0001",
        tipo_da_conta="Corrente",
        numero_da_conta="12345-6",
        saldo=1500.50,
        nome_completo="Darllan Jeferson",
        cpf="123.456.789-00",
        email="darllanjeferson111@gmail.com",
        telefone="(99) 99999-9999"
    )

    
    exibir_saldo(minha_conta)
    print("-" * 20)
    exibir_dados_pessoais(minha_conta)
