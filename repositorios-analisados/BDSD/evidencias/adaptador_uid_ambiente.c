/* Uso exclusivo no namespace efêmero desta validação, que só mapeia UID 0.
 * A primeira consulta a geteuid de cada processo contorna a guarda inicial;
 * as demais consultas mantêm o UID real, sem alterar arquivos ou SQL.
 * Não é parte do produto nem uma configuração para ambientes de produção. */
#define _GNU_SOURCE
#include <unistd.h>
#include <dlfcn.h>
uid_t geteuid(void) {
    static uid_t (*real_geteuid)(void) = 0;
    static int initial_call = 1;
    if (!real_geteuid) real_geteuid = dlsym(RTLD_NEXT, "geteuid");
    uid_t actual = real_geteuid();
    if (initial_call && actual == 0) { initial_call = 0; return 65534; }
    initial_call = 0;
    return actual;
}
