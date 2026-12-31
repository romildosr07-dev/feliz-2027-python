# Feliz 2027 em Python

Show de fogos de Ano Novo feito com Python e Pygame: os foguetes sobem, uma
explosão forma o número **2027** e a frase "Feliz Ano Novo!" aparece na tela.

Projeto do canal **Que Django é Isso**.

## Como rodar

Requer o [uv](https://docs.astral.sh/uv/).

```bash
uv venv --python 3.12
source .venv/bin/activate
uv pip install pygame==2.6.1
python fogos.py
```

No Windows, ative o ambiente com `.venv\Scripts\activate`.

O show abre em tela cheia, no formato vertical (9:16). Se houver um monitor em
retrato, ele é usado; senão, abre no primeiro monitor, com faixas pretas nas
laterais.

## Controles

- **Espaço:** reinicia o show
- **Esc:** fecha a janela

## Como funciona

1. Nos primeiros 7 segundos, 14 foguetes sobem e estouram em 110 faíscas cada.
   As faíscas sofrem gravidade e resistência do ar.
2. Aos 7 segundos, uma explosão sai do centro e seus pontos se juntam para
   formar o "2027". As posições vêm dos pixels do próprio texto.
3. Aos 10 segundos, a frase aparece aos poucos.

O rastro vem de escurecer a tela um pouco a cada quadro, em vez de apagá-la.
O brilho é uma cópia reduzida e borrada da imagem, somada por cima dela.

A semente aleatória é fixa, então os foguetes saem com os mesmos horários,
posições e cores toda vez, o que ajuda na hora de gravar.

## Para personalizar

Em `fogos.py`:

| O que mudar | Onde |
| --- | --- |
| Cores dos fogos | `CORES` |
| Queda das faíscas | `GRAVIDADE` |
| Momento em que o número aparece | `HORA_DO_2027` |
| Momento em que a frase aparece | `HORA_DA_FRASE` |
| Número formado pela explosão | `pontos_do_texto("2027", ...)` |
| Texto da frase | `fonte_frase.render("Feliz Ano Novo!", ...)` |
| Tamanho do rastro | `rastro.fill(...)`: valores menores deixam o rastro maior |
| Sorteio dos foguetes | `random.seed(2027)` |
