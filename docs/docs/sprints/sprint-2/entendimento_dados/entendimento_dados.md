# Entendimento dos Dados de Monitoramento

## Contexto Geral  
Este projeto utiliza coleiras equipadas com GPS para monitorar a fauna do Pantanal (MS), com o objetivo de compreender deslocamentos, uso do espaço e padrões de comportamento animal. Essas informações são fundamentais para análises ecológicas, conservação da biodiversidade e desenvolvimento de modelos preditivos.  

Até o momento, foram coletados dados de três animais:  
- **Macaco-prego**  
- **Quati**  
- **Jaguatirica**  

### Principais Campos do Dataset ex:(`brutus2.txt`)  
| Campo         | Descrição |
|---------------|-----------|
| `markacu`     | Identificador numérico da linha de registro |
| `x.cor`, `y.cor` | Coordenadas UTM registradas |
| `x`, `y`      | Repetição das coordenadas em outro sistema de referência |
| `alt`         | Altitude medida (em metros) |
| `date`        | Data e hora da coleta em formato completo (AAAA-MM-DD HH:MM:SS) |
| `jdat`        | Contagem juliana (dia do ano) |
| `dias.monitor`| Número de dias desde o início do monitoramento |
| `h`           | Hora do dia no formato numérico |
| `ampm`        | Indicador de período (manhã/tarde) |
| `mark`        | Identificador do registro na sequência |
| `ID`          | Nome/identificação do animal monitorado (ex.: `brutus`) |  

### Formato e Organização  
- **Formato original**: arquivo texto plano (`.txt`) em estrutura semelhante a CSV (valores separados por vírgulas).  
- **Unidade de observação**: cada linha corresponde a um ponto de GPS coletado em um instante de tempo.  
- **Período**: datas sequenciais, variando em intervalos de minutos até horas.  
- **Consistência**: os dados incluem tanto valores plausíveis (ex.: altitude ~90 m) quanto registros anômalos (altitudes negativas ou muito elevadas), que precisarão ser tratados.  

## Importância do Tratamento  
Antes da análise estatística ou modelagem, o dataset exige:  
1. **Remoção de registros inválidos** (ex.: coordenadas ou altitudes impossíveis).  
2. **Padronização temporal** (intervalos de coleta irregulares).  
3. **Criação de variáveis derivadas**, como distância percorrida, velocidade e padrões de atividade.  
4. **Integração entre indivíduos** (quando comparados os três animais).  

