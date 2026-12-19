# ransomware-keylogger-python
Estudo inicial sobre Ransomware, Keylogger e segurança digital utilizando Python.

# Projeto: Estudo sobre Ransomware e Keylogger com Python

## 1. Introdução

Neste projeto, vou apresentar um estudo sobre dois tipos de malware bastante conhecidos: Ransomware e Keylogger.

O objetivo é entender como eles funcionam, quais riscos podem trazer para os usuários e como podemos nos proteger.

Utilizei como referência a linguagem Python, que permite criar scripts e estudar diferentes funcionalidades relacionadas à segurança da informação.

Como estou começando na área de cibersegurança, este projeto também foi uma oportunidade para conhecer melhor algumas ameaças digitais.

## 2. O que é Ransomware?

Ransomware é um tipo de malware que bloqueia ou criptografa arquivos de uma vítima e exige um pagamento para tentar devolver o acesso aos dados.

Por exemplo, imagine uma pessoa que possui várias fotos e documentos importantes no computador. Um ransomware pode criptografar esses arquivos, impedindo que sejam abertos normalmente.

Depois disso, o criminoso pode apresentar uma mensagem exigindo dinheiro para fornecer uma suposta solução.

Esse tipo de ataque pode causar grandes prejuízos para pessoas e empresas.

### Como funciona?

1. O malware consegue entrar no computador.
2. Localiza arquivos importantes.
3. Criptografa os arquivos.
4. Impede o acesso normal aos dados.
5. Apresenta uma mensagem exigindo pagamento.

## 3. Simulação de Ransomware com Python

Uma maneira de estudar esse funcionamento é criar arquivos de teste e utilizar Python para entender o processo de criptografia e descriptografia.

A biblioteca Cryptography possui recursos que permitem trabalhar com criptografia de arquivos.

Neste estudo, a ideia é trabalhar somente com arquivos fictícios criados para o laboratório, sem atingir documentos pessoais ou arquivos de terceiros.

A descriptografia permite recuperar o conteúdo utilizando a chave correta.

### Exemplo de mensagem de resgate

**ATENÇÃO!**

Seus arquivos foram criptografados nesta simulação.

Este é apenas um exemplo educativo para demonstrar como uma mensagem de ransomware pode aparecer.

Nenhum arquivo real foi sequestrado e nenhum pagamento é necessário.

## 4. O que é Keylogger?

Keylogger é um tipo de programa que registra as teclas digitadas em um teclado.

Esse tipo de malware pode ser utilizado por criminosos para tentar descobrir informações como:

- Senhas.
- Mensagens pessoais.
- Dados de acesso.
- Informações digitadas em formulários.

O grande perigo é que a pessoa pode não perceber que está sendo monitorada.

### Como funciona?

De maneira geral, um keylogger monitora os eventos do teclado e registra as informações capturadas.

Essas informações podem ser armazenadas em arquivos ou enviadas para outra pessoa quando o malware possui essa funcionalidade.

## 5. Simulação de Keylogger com Python

Para estudar esse conceito de forma segura, podemos criar um programa que registra apenas textos digitados manualmente dentro do próprio programa.

Exemplo:

```python
# Simulação educativa de registro de texto

while True:
    texto = input("Digite algo (ou sair): ")

    if texto.lower() == "sair":
        break

    with open("registro.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(texto + "\n")

print("Simulação finalizada!")
```

Esse exemplo não captura o teclado do computador nem monitora outros programas. Ele apenas registra os textos que o próprio usuário digita no terminal.

## 6. Como se proteger desses malwares?

Existem algumas medidas importantes para evitar problemas com ransomware e keyloggers:

- Utilizar antivírus atualizado.
- Não abrir arquivos suspeitos.
- Evitar baixar programas de sites desconhecidos.
- Manter o Windows e outros sistemas atualizados.
- Utilizar senhas fortes.
- Ativar autenticação em duas etapas.
- Fazer backups dos arquivos importantes.
- Evitar clicar em links desconhecidos.
- Não instalar programas sem verificar sua origem.

Uma das medidas mais importantes contra ransomware é manter cópias de segurança dos arquivos em locais separados do computador.

## 7. O que aprendi com esse projeto?

Com esse estudo, consegui entender melhor o funcionamento de dois tipos de malware muito conhecidos.

Aprendi que o ransomware pode impedir o acesso a arquivos por meio da criptografia e que o keylogger pode registrar informações digitadas pelo usuário.

Também conheci algumas possibilidades de utilização do Python na área de segurança da informação.

O projeto me ajudou a perceber a importância de manter os sistemas protegidos e tomar cuidado com arquivos e programas desconhecidos.

## 8. Conclusão

Concluo que estudar malware é importante para entender os riscos que existem no ambiente digital.

Mesmo sendo um estudo inicial, consegui aprender conceitos importantes sobre ransomware, keylogger e formas de prevenção.

Pretendo continuar estudando Python e cibersegurança para desenvolver mais conhecimentos e futuramente trabalhar na área de segurança da informação.

## 9. Referências

- Python: https://docs.python.org/3/
- Cryptography: https://cryptography.io/
- Pynput: https://pypi.org/project/pynput/
- GitHub: https://github.com/

---

**Área:** Cibersegurança

**Linguagem utilizada nos exemplos:** Python

**Tipo de projeto:** Estudo documentado

**Objetivo:** Conhecer malwares e aprender formas de prevenção.
