donos = {"11": "3","12": "1","13":"2","14":"3","15": "1"}
for linha in open("acessos.log"):
        if "/consultas/" in linha:
                partes = linha.split()
                paciente = partes[2].replace("paciente=", "")
                consultas = partes[4].replace("/consultas/", "")
                if donos[consultas] != paciente: print("ALERTA",paciente, consultas)
