# PID Controller para Robô NAO

Este projeto implementa um controlador PID simples para controlar a articulação `LShoulderPitch` do robô humanoide NAO utilizando a API NAOqi.

## Arquivos

- `main.py`: Script principal que conecta ao robô, lê o ângulo atual da articulação, calcula o comando do PID e movimenta o braço até o ângulo alvo.

## Requisitos

- Python 2.7 (compatível com NAOqi)
- SDK NAOqi instalado e configurado
- Conexão de rede com o robô NAO

## Instalação

1. Clone este repositório:

```bash
git clone https://github.com/vitor-souza-ime/pid_nao.git
cd pid_nao
````

2. Certifique-se de ter o NAOqi SDK instalado e configurado para o seu ambiente Python.

## Uso

1. Edite o arquivo `main.py` para definir o endereço IP do seu robô NAO na variável `robot_ip`.

```python
robot_ip = "10.0.1.101"  # Substitua pelo IP do seu robô
```

2. Execute o script:

```bash
python main.py
```

O programa irá:

* Conectar ao robô
* Ler continuamente o ângulo da articulação `LShoulderPitch`
* Aplicar o controle PID para mover a articulação até o ângulo alvo (`1.0` radianos)
* Parar quando o erro for menor que 0.1 radianos

## Parâmetros do PID

Os parâmetros podem ser ajustados no início do arquivo `main.py`:

```python
Kp = 0.5
Ki = 0.2
Kd = 0.05
```

## Observações

* O script mantém a rigidez da articulação ativa durante o controle.
* O controle é feito em loop com intervalo de 0.1 segundos.
* Para parar o programa antes do alvo, use Ctrl+C.
* Após a finalização, a articulação pode ser colocada em modo repouso descomentando a linha `motion.rest()`.

## Referências

* [Documentação NAOqi](https://developer.softbankrobotics.com/naoqi-developer-guide)
* [Robô NAO - SoftBank Robotics](https://www.softbankrobotics.com/emea/en/nao)

---
