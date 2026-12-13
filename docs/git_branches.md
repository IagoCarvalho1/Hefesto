# Guia de Padrões de Branches (Git)

Referência rápida para manter o repositório organizado em padrão profissional de engenharia de software.

---

## 1. Fluxos de Trabalho Profissionais

### GitHub Flow (Recomendado para este projeto)
Padrão adotado por startups, Big Techs e times ágeis:
* **`main`**: única branch permanente, sempre estável e pronta para produção.
* **Branches curtas**: para cada tarefa, crie uma branch a partir da `main`, desenvolva, teste, faça *merge* via Pull Request (PR) e apague a branch temporária.

### Git Flow (Times grandes com releases agendadas)
* **`main`**: código em produção.
* **`develop`**: branch de integração onde novas features são reunidas antes da release.
* **`release/*`**: estabilização e testes finais antes de subir para `main`.
* **`hotfix/*`**: correção emergencial criada direto a partir da `main`.

---

## 2. Nomenclatura de Branches

Use sempre letras minúsculas separadas por hífen (`kebab-case`) com um prefixo claro:

| Prefixo | Finalidade | Exemplo |
| :--- | :--- | :--- |
| `feat/` | Nova funcionalidade | `feat/integracao-telegram` |
| `fix/` | Correção de bug | `fix/filtro-desconto-amazon` |
| `hotfix/` | Correção urgente em produção | `hotfix/token-expirado` |
| `refactor/` | Melhoria interna sem mudar comportamento | `refactor/separar-core-index` |
| `docs/` | Documentação (`README.md`, guias) | `docs/guia-arquitetura` |
| `chore/` | Manutenção, dependências, configs | `chore/setup-venv` |

---

## 3. Comandos do Dia a Dia (GitHub Flow)

```bash
# 1. Garantir que a main está atualizada
git checkout main
git pull origin main

# 2. Criar uma nova branch para a tarefa
git checkout -b feat/integracao-telegram

# 3. Salvar alterações com commits claros (Conventional Commits)
git add .
git commit -m "feat: adiciona serviço de envio para Telegram"

# 4. Enviar a branch para o GitHub
git push -u origin feat/integracao-telegram
```

Depois de testar e aprovar o Pull Request no GitHub, faça o *merge* na `main` e apague a branch antiga.

---

## 4. Como criar cada branch no Git Flow (e quando usar)

O comando é sempre `git checkout -b <nova-branch>` — o segredo é **em qual branch base você está** antes de criar:

### `develop` — Base de desenvolvimento (cria 1 vez no projeto)
* **Quando usar:** Para juntar todas as funcionalidades novas antes de publicar em produção.
* **Origem:** `main`
```bash
git checkout main
git checkout -b develop
git push -u origin develop
```

### `feat/*` — Nova funcionalidade
* **Quando usar:** Sempre que for construir algo novo (ex.: integração com Telegram, filtro de ofertas).
* **Origem:** `develop` (no Git Flow) ou `main` (no GitHub Flow)
```bash
git checkout develop
git checkout -b feat/integracao-telegram
```

### `release/*` — Preparação de versão
* **Quando usar:** Quando a `develop` já tem tudo pronto para uma nova versão e você precisa congelar novas features para fazer testes finais e ajustes de versão.
* **Origem:** `develop`
```bash
git checkout develop
git checkout -b release/v1.0.0
```

### `hotfix/*` — Correção urgente em produção
* **Quando usar:** Quando um bug crítico quebra o sistema que já está rodando em produção (`main`) e não pode esperar a próxima release.
* **Origem:** `main`
```bash
git checkout main
git checkout -b hotfix/token-expirado
```

> **Dica rápida:** Use `git branch` a qualquer momento para listar suas branches locais e ver (com `*`) em qual você está agora.

---

## 5. Checklist de Segurança antes do `git push`

- [ ] `.env` está no `.gitignore` (nunca subir senhas, chaves AWS ou tokens).
- [ ] `.venv/` e `__pycache__/` estão no `.gitignore`.
- [ ] Código testado localmente antes de abrir PR ou fazer *merge* na `main`.
