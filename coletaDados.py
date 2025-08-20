import psutil, datetime, time, pandas;

dados = [];

while(True):
    horarioAtual = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S");
    
    usoCpu = psutil.cpu_percent();
    usoMemoria = psutil.virtual_memory().percent;
    usoDisco = psutil.disk_usage('/').percent;

    dados.append([horarioAtual, usoCpu, usoMemoria, usoDisco]);

    df = pandas.DataFrame(dados, columns=['timestamp', 'cpu', 'ram', 'disco']);
    df.to_csv("coletaDados.csv", encoding="utf-8", index=False);

    print('Dados coletados ({})'.format(horarioAtual));
    time.sleep(10);