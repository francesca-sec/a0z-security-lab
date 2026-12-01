
const formulario = document.getElementById("login-form");
const usuario = document.getElementById("usuario");
const senha = document.getElementById("senha");
const mensagemLogin = document.getElementById("mensagem-login");
const areaRestrita = document.getElementById("area-restrita");
const logout = document.getElementById("logout");

async function verificarSessao() {
    try {
        const resposta = await fetch("/sessao");
        const dados = await resposta.json();

        areaRestrita.hidden = !dados.autenticado;
        formulario.hidden = dados.autenticado;
    } catch (erro) {
        mensagemLogin.textContent = "Não foi possível verificar a sessão.";
    }
}

formulario.addEventListener("submit", async function (evento) {
    evento.preventDefault();

    const usuarioInformado = usuario.value.trim();
    const senhaInformada = senha.value;

    if (
        usuarioInformado.length > 50 ||
        senhaInformada.length > 100
    ) {
        mensagemLogin.textContent = "Dados de entrada inválidos.";
        return;
    }

    if (!usuarioInformado || !senhaInformada) {
        mensagemLogin.textContent = "Preencha usuário e senha.";
        return;
    }

    try {
        const resposta = await fetch("/login", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                usuario: usuarioInformado,
                senha: senhaInformada
            })
        });

        const dados = await resposta.json();

        mensagemLogin.textContent = dados.mensagem;

        if (resposta.ok && dados.autenticado) {
            formulario.reset();
            formulario.hidden = true;
            areaRestrita.hidden = false;
        }
    } catch (erro) {
        mensagemLogin.textContent = "Erro ao conectar com o servidor.";
    }
});

logout.addEventListener("click", async function () {
    try {
        const resposta = await fetch("/logout", {
            method: "POST"
        });

        if (!resposta.ok) {
            mensagemLogin.textContent = "Não foi possível encerrar a sessão.";
            return;
        }

        formulario.reset();
        formulario.hidden = false;
        areaRestrita.hidden = true;
        mensagemLogin.textContent = "Sessão encerrada.";
    } catch (erro) {
        mensagemLogin.textContent = "Erro ao conectar com o servidor.";
    }
});

verificarSessao();
