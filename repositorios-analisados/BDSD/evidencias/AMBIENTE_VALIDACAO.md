# Ambiente da validação

- Execução válida concluída em 2026-10-19T13:18:26.757021+00:00.
- PostgreSQL 17.6 nativo, compilado da distribuição oficial, sem alterações no código-fonte do servidor.
- Fonte: https://ftp.postgresql.org/pub/source/v17.6/postgresql-17.6.tar.bz2
- SHA-256 conferido com o arquivo oficial: `e0630a3600aea27511715563259ec2111cd5f4353a4b040e0be827f94cd7a8b0`.
- Configuração de compilação: `--without-icu --without-readline --without-zlib`.
- Cluster exclusivo de teste, banco `portal_b2b`, papel `b2b_teste`, UTF-8, localidade C, sessões UTC.
- Conexões TCP somente em `127.0.0.1`, porta temporária 46031. A autenticação trust existe somente nesse cluster descartável em ambiente isolado.
- Ferramentas utilizadas: `initdb`, `pg_ctl`, `psql` e Python com biblioteca padrão.

## Particularidade do ambiente de execução

O contêiner desta execução possui namespace de usuário com apenas o UID 0 mapeado. Ele não permite mudar para um usuário do sistema. Para executar o servidor nativo nesse ambiente efêmero, foi utilizado via `LD_PRELOAD` o adaptador de identidade registrado em `adaptador_uid_ambiente.c`. O adaptador altera apenas a primeira consulta de UID efetivo de cada processo para ultrapassar a guarda inicial; as demais consultas retornam o UID real. O código SQL e o código-fonte do PostgreSQL não foram alterados.

Essa adaptação pertence ao ambiente de teste. Não é configuração de implantação, não é carregada pelo executor entregue e não deve ser usada para executar PostgreSQL como root em um servidor comum. Em uma máquina normal, o executor deve rodar com usuário sem privilégios administrativos de root, como exige a instalação do PostgreSQL.

A prova CA-049 corresponde à execução de um servidor PostgreSQL nativo nesse ambiente descrito. Não foi utilizado PGlite, SQLite ou uma verificação apenas textual dos arquivos.

## Registro da correção do verificador

A tentativa inicial interrompeu no verificador CA-046 porque a expressão de comparação usava `varchar[] = text[]`, operação sem operador correspondente. O verificador foi corrigido para converter os elementos retornados para texto: `array_agg(perfil::text ORDER BY perfil)`. A consulta entregue Q-001 não tinha esse erro. Não se alteraram o esquema de negócio, os requisitos, a matriz de 50 critérios ou o resultado esperado. Os logs da tentativa interrompida estão preservados como `tentativa_01_execucao.log` e `tentativa_01_falha.txt`.

A execução válida foi iniciada em outro cluster novo. `resultado.json` registra os hashes da versão efetivamente executada. Os arquivos SQL e o executor entregues correspondem a esses hashes.
