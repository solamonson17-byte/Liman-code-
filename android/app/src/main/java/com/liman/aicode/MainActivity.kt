package com.liman.aicode

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

private val Purple = Color(0xFF8B5CF6)
private val Bg = Color(0xFF0B0A12)
private val Panel = Color(0xFF171522)
private val Card = Color(0xFF211E30)
private val Muted = Color(0xFFB8B2C8)
private val Border = Color(0xFF383248)

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            MaterialTheme(colorScheme = darkColorScheme(
                primary = Purple, background = Bg, surface = Panel,
                onPrimary = Color.White, onBackground = Color.White, onSurface = Color.White
            )) { LimanApp() }
        }
    }
}

@Composable
private fun LimanApp() {
    var entered by remember { mutableStateOf(false) }
    var demoMode by remember { mutableStateOf(false) }
    var email by remember { mutableStateOf("") }
    var page by remember { mutableStateOf("Início") }
    var profileMenu by remember { mutableStateOf(false) }
    var legalPage by remember { mutableStateOf("") }

    if (!entered) {
        LoginPreview(
            email = email,
            onEmail = { email = it },
            onDemo = { demoMode = true; entered = true }
        )
        return
    }

    Surface(Modifier.fillMaxSize(), color = Bg) {
        Column(Modifier.fillMaxSize()) {
            Row(
                Modifier.fillMaxWidth().background(Panel).padding(horizontal = 16.dp, vertical = 13.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                Column(Modifier.weight(1f)) {
                    Text("LIMAN CODE", color = Color.White, fontSize = 18.sp, fontWeight = FontWeight.Black, letterSpacing = 1.5.sp)
                    Text(if (demoMode) "ACESSO DE TESTE • SEM CONTA" else "ESPAÇO PESSOAL", color = Muted, fontSize = 9.sp, letterSpacing = 1.sp)
                }
                if (page != "Início") {
                    TextButton(onClick = { page = "Início" }) {
                        Text("← Início", color = Purple, fontWeight = FontWeight.Bold)
                    }
                }
                Box {
                    TextButton(onClick = { profileMenu = true }) {
                        Text("Perfil  ▾", color = Purple, fontWeight = FontWeight.Bold)
                    }
                    DropdownMenu(expanded = profileMenu, onDismissRequest = { profileMenu = false }, modifier = Modifier.background(Card)) {
                        DropdownMenuItem(text = { Text("Perfil e configurações", color = Color.White) }, onClick = { page = "Configurações"; profileMenu = false })
                        DropdownMenuItem(text = { Text("Termos de Uso e responsabilidade", color = Color.White) }, onClick = { page = "Termos"; profileMenu = false })
                        DropdownMenuItem(text = { Text("Política de privacidade", color = Color.White) }, onClick = { page = "Privacidade"; profileMenu = false })
                        DropdownMenuItem(text = { Text("Sair da conta", color = Color.White) }, onClick = { entered = false; demoMode = false; page = "Início"; profileMenu = false })
                    }
                }
            }

            when (page) {
                "Início" -> HomeScreen(onOpen = { page = it })
                "Conversar" -> ChatScreen()
                "Equipe" -> TeamScreen()
                "Pagamentos" -> PaymentsScreen()
                "Códigos" -> CodesScreen()
                "Biblioteca" -> LibraryScreen(demoMode)
                "Configurações" -> SettingsScreen(email, demoMode, onLegal = { page = it }, onLogout = { entered = false; demoMode = false; page = "Início" })
                "Termos" -> LegalScreen("Termos de Uso e responsabilidade")
                "Privacidade" -> LegalScreen("Política de privacidade")
                else -> HomeScreen(onOpen = { page = it })
            }

            NavigationBar(containerColor = Panel, contentColor = Muted) {
                val items = listOf("Início", "Conversar", "Equipe", "Pagamentos", "Códigos", "Biblioteca")
                items.forEach { item ->
                    NavigationBarItem(
                        selected = page == item,
                        onClick = { page = item },
                        icon = { Text(navSymbol(item), fontSize = 17.sp) },
                        label = { Text(item, fontSize = 8.sp, maxLines = 1) },
                        colors = NavigationBarItemDefaults.colors(
                            selectedIconColor = Purple, selectedTextColor = Purple,
                            indicatorColor = Card, unselectedIconColor = Muted, unselectedTextColor = Muted
                        )
                    )
                }
            }
        }
    }
}

private fun navSymbol(item: String) = when (item) {
    "Início" -> "⌂"
    "Conversar" -> "✦"
    "Equipe" -> "▦"
    "Pagamentos" -> "◇"
    "Códigos" -> "▤"
    else -> "▣"
}

@Composable
private fun LoginPreview(email: String, onEmail: (String) -> Unit, onDemo: () -> Unit) {
    Column(
        Modifier.fillMaxSize().background(Bg).verticalScroll(rememberScrollState()).padding(24.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.Center
    ) {
        Text("LC", color = Purple, fontSize = 58.sp, fontWeight = FontWeight.Black)
        Text("LIMAN CODE", color = Color.White, fontSize = 25.sp, fontWeight = FontWeight.Black, letterSpacing = 2.sp)
        Text("Seu espaço de inteligência e criação", color = Muted, fontSize = 12.sp)
        Spacer(Modifier.height(30.dp))
        Surface(color = Panel, shape = RoundedCornerShape(22.dp), modifier = Modifier.fillMaxWidth()) {
            Column(Modifier.padding(20.dp)) {
                Text("Entrar com e-mail", color = Color.White, fontSize = 20.sp, fontWeight = FontWeight.Bold)
                Text("Digite seu e-mail. O acesso definitivo será confirmado por um código enviado para sua caixa de entrada.", color = Muted, fontSize = 12.sp)
                Spacer(Modifier.height(14.dp))
                OutlinedTextField(
                    value = email, onValueChange = onEmail, modifier = Modifier.fillMaxWidth(),
                    label = { Text("Seu e-mail") }, singleLine = true,
                    keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Email, capitalization = androidx.compose.ui.text.input.KeyboardCapitalization.None, autoCorrect = false),
                    placeholder = { Text("exemplo@email.com") },
                    colors = inputColors()
                )
                Spacer(Modifier.height(12.dp))
                Button(onClick = {}, enabled = false, modifier = Modifier.fillMaxWidth().height(49.dp)) {
                    Text("Enviar código por e-mail")
                }
                OutlinedTextField(value = "", onValueChange = {}, enabled = false, modifier = Modifier.fillMaxWidth(), label = { Text("Código de 6 dígitos") }, colors = inputColors())
                Text("O código terá validade de 15 minutos após ser emitido pelo servidor. Login ainda não conectado: nenhum e-mail ou código é enviado nesta prévia.", color = Color(0xFFFFD28A), fontSize = 11.sp)
                Spacer(Modifier.height(18.dp))
                OutlinedButton(onClick = onDemo, modifier = Modifier.fillMaxWidth()) {
                    Text("Acessar prévia do aplicativo", color = Purple)
                }
                Text("A prévia permite testar as telas. Não cria conta nem envia mensagens a uma IA.", color = Muted, fontSize = 10.sp)
            }
        }
        Spacer(Modifier.height(18.dp))
        Text("Liman Coach próprio: em pesquisa e desenvolvimento.", color = Muted, fontSize = 10.sp)
    }
}

@Composable
private fun HomeScreen(onOpen: (String) -> Unit) {
    LazyColumn(Modifier.fillMaxSize().padding(18.dp), verticalArrangement = Arrangement.spacedBy(14.dp)) {
        item {
            Surface(color = Color(0xFF211936), shape = RoundedCornerShape(22.dp), modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.padding(20.dp)) {
                    Text("BEM-VINDO AO LIMAN CODE", color = Color(0xFFD5C2FF), fontSize = 10.sp, fontWeight = FontWeight.Bold, letterSpacing = 1.4.sp)
                    Spacer(Modifier.height(7.dp))
                    Text("Seu próximo projeto começa aqui.", color = Color.White, fontSize = 23.sp, fontWeight = FontWeight.Bold)
                    Text("Um espaço organizado para conversar, criar e acompanhar seus recursos.", color = Muted, fontSize = 12.sp)
                    Spacer(Modifier.height(14.dp))
                    Button(onClick = { onOpen("Conversar") }, modifier = Modifier.fillMaxWidth()) { Text("Abrir conversa com a IA") }
                }
            }
        }
        item { Text("ÁREAS DO LIMAN CODE", color = Muted, fontSize = 10.sp, fontWeight = FontWeight.Bold, letterSpacing = 1.2.sp) }
        items(listOf(
            Triple("Conversar", "Escolha e acompanhe os modelos Liman Coach.", "✦"),
            Triple("Equipe", "Conheça o escritório e as funções dos agentes.", "▦"),
            Triple("Pagamentos", "Consulte os planos. Compras ainda bloqueadas.", "◇"),
            Triple("Códigos", "Área preparada para códigos gerados pelo servidor.", "▤"),
            Triple("Biblioteca", "Seus materiais e conversas salvos.", "▣")
        )) { entry ->
            Surface(color = Card, shape = RoundedCornerShape(16.dp), modifier = Modifier.fillMaxWidth()) {
                Row(Modifier.padding(15.dp), verticalAlignment = Alignment.CenterVertically) {
                    Text(entry.third, color = Purple, fontSize = 25.sp)
                    Spacer(Modifier.width(13.dp))
                    Column(Modifier.weight(1f)) {
                        Text(entry.first, color = Color.White, fontWeight = FontWeight.Bold)
                        Text(entry.second, color = Muted, fontSize = 11.sp)
                    }
                    TextButton(onClick = { onOpen(entry.first) }) { Text("Abrir", color = Purple) }
                }
            }
        }
    }
}

@Composable
private fun ChatScreen() {
    val models = listOf(
        "Liman Coach 2.6 Mini",
        "Liman Coach 3.2",
        "Liman Coach 6.3",
        "Liman Coach 142.45"
    )
    var selectedModel by remember { mutableStateOf(models.first()) }
    var modelMenu by remember { mutableStateOf(false) }
    var message by remember { mutableStateOf("") }
    var previewNotice by remember { mutableStateOf("") }
    val sentMessages = remember { mutableStateListOf<String>() }

    Column(
        Modifier.fillMaxSize().padding(horizontal = 16.dp, vertical = 12.dp),
        verticalArrangement = Arrangement.spacedBy(10.dp)
    ) {
        Text("Conversar com a IA", color = Color.White, fontSize = 23.sp, fontWeight = FontWeight.Bold)
        Text("Um espaço de conversa profissional do Liman Code", color = Muted, fontSize = 12.sp)

        Box(Modifier.fillMaxWidth(), contentAlignment = Alignment.Center) {
            Surface(color = Panel, shape = RoundedCornerShape(16.dp), modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.padding(13.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                    Text("MODELO SELECIONADO", color = Muted, fontSize = 9.sp, fontWeight = FontWeight.Bold, letterSpacing = 1.2.sp)
                    Spacer(Modifier.height(5.dp))
                    Box {
                        OutlinedButton(onClick = { modelMenu = true }) {
                            Text("$selectedModel  ▾", color = Color.White, fontWeight = FontWeight.Bold)
                        }
                        DropdownMenu(
                            expanded = modelMenu,
                            onDismissRequest = { modelMenu = false },
                            modifier = Modifier.background(Card)
                        ) {
                            models.forEach { model ->
                                DropdownMenuItem(
                                    text = { Text(model, color = Color.White) },
                                    onClick = { selectedModel = model; modelMenu = false }
                                )
                            }
                        }
                    }
                    Text("Em desenvolvimento • nenhum modelo está conectado ainda", color = Color(0xFFFFD28A), fontSize = 10.sp)
                }
            }
        }

        Surface(
            color = Color(0xFF08080D),
            shape = RoundedCornerShape(16.dp),
            modifier = Modifier.weight(1f).fillMaxWidth().border(1.dp, Border, RoundedCornerShape(16.dp))
        ) {
            if (sentMessages.isEmpty()) {
                Column(
                    Modifier.fillMaxSize().padding(20.dp),
                    horizontalAlignment = Alignment.CenterHorizontally,
                    verticalArrangement = Arrangement.Center
                ) {
                    Text("✦", color = Purple, fontSize = 38.sp)
                    Spacer(Modifier.height(8.dp))
                    Text("Como posso ajudar?", color = Color.White, fontSize = 20.sp, fontWeight = FontWeight.Bold)
                    Text("Escolha um modelo acima e escreva sua mensagem abaixo.", color = Muted, fontSize = 12.sp)
                    Spacer(Modifier.height(8.dp))
                    Text("A conversa está em modo de teste. Ainda não existe resposta de IA conectada.", color = Muted, fontSize = 10.sp)
                }
            } else {
                LazyColumn(
                    Modifier.fillMaxSize().padding(12.dp),
                    verticalArrangement = Arrangement.spacedBy(10.dp)
                ) {
                    items(sentMessages) { sent ->
                        Surface(color = Card, shape = RoundedCornerShape(13.dp), modifier = Modifier.fillMaxWidth()) {
                            Column(Modifier.padding(12.dp)) {
                                Text("VOCÊ", color = Purple, fontSize = 9.sp, fontWeight = FontWeight.Bold)
                                Text(sent, color = Color.White, fontSize = 13.sp)
                            }
                        }
                    }
                    item {
                        Surface(color = Panel, shape = RoundedCornerShape(13.dp), modifier = Modifier.fillMaxWidth()) {
                            Column(Modifier.padding(12.dp)) {
                                Text("LIMAN CODE • MODO DE TESTE", color = Color(0xFFFFD28A), fontSize = 9.sp, fontWeight = FontWeight.Bold)
                                Text("Sua mensagem aparece aqui para testar a interface, mas ainda não foi enviada a um modelo. O Liman Coach não está conectado.", color = Muted, fontSize = 11.sp)
                            }
                        }
                    }
                }
            }
        }

        if (previewNotice.isNotBlank()) {
            Text(previewNotice, color = Color(0xFFFFD28A), fontSize = 10.sp)
        }

        Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            OutlinedTextField(
                value = message,
                onValueChange = { message = it; previewNotice = "" },
                modifier = Modifier.weight(1f),
                placeholder = { Text("Escreva sua mensagem…", color = Muted) },
                maxLines = 4,
                keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Text),
                colors = inputColors()
            )
            Button(
                onClick = {
                    val clean = message.trim()
                    if (clean.isNotEmpty()) {
                        sentMessages.add(clean)
                        message = ""
                        previewNotice = "Mensagem adicionada à prévia. Nenhuma IA respondeu ou recebeu o conteúdo."
                    }
                },
                enabled = message.isNotBlank(),
                modifier = Modifier.height(54.dp),
                contentPadding = PaddingValues(horizontal = 15.dp)
            ) {
                Text("Enviar")
            }
        }
    }
}

@Composable
private fun ModelStatusCard(name: String, subtitle: String, status: String, primary: Boolean) {
    Surface(
        color = Card, shape = RoundedCornerShape(15.dp), modifier = Modifier.fillMaxWidth()
            .border(if (primary) 1.dp else 0.dp, if (primary) Purple else Color.Transparent, RoundedCornerShape(15.dp))
    ) {
        Column(Modifier.padding(14.dp)) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text(name, color = Color.White, fontWeight = FontWeight.Bold, modifier = Modifier.weight(1f))
                Text("Indisponível", color = Color(0xFFFFD28A), fontSize = 9.sp)
            }
            Text(subtitle, color = Muted, fontSize = 11.sp)
            Text(status, color = Muted, fontSize = 10.sp)
        }
    }
}

@Composable
private fun TeamScreen() {
    LazyColumn(Modifier.fillMaxSize().padding(18.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
        item {
            Text("Equipe Liman", color = Color.White, fontSize = 23.sp, fontWeight = FontWeight.Bold)
            Text("Um escritório para agentes especializados, coordenados por um diretor.", color = Muted, fontSize = 12.sp)
        }
        item {
            Surface(color = Color(0xFF1B1930), shape = RoundedCornerShape(22.dp), modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.padding(16.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                    Text("ESCRITÓRIO LIMAN", color = Color(0xFFD6C5FF), fontSize = 10.sp, fontWeight = FontWeight.Bold, letterSpacing = 2.sp)
                    Spacer(Modifier.height(14.dp))
                    Row(horizontalArrangement = Arrangement.spacedBy(9.dp), verticalAlignment = Alignment.Bottom) {
                        OfficeDesk("Analista", "Pesquisa")
                        OfficeDesk("Designer", "Criação")
                        OfficeDesk("Programador", "Código")
                    }
                    Spacer(Modifier.height(13.dp))
                    Surface(color = Color(0xFF3A2B58), shape = RoundedCornerShape(14.dp), modifier = Modifier.fillMaxWidth()) {
                        Column(Modifier.padding(14.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                            Text("◈", color = Color.White, fontSize = 27.sp)
                            Text("DIRETOR", color = Color.White, fontWeight = FontWeight.Black)
                            Text("Coordena tarefas e conversa com você", color = Muted, fontSize = 10.sp)
                        }
                    }
                    Spacer(Modifier.height(8.dp))
                    Text("Visual ilustrativo do escritório — agentes ainda não estão ativos.", color = Muted, fontSize = 9.sp)
                }
            }
        }
        item { Text("FUNÇÕES PLANEJADAS", color = Muted, fontSize = 10.sp, fontWeight = FontWeight.Bold) }
        items(listOf("Diretor — organiza e distribui tarefas", "Programador — trabalha em projetos de código", "Designer — planeja interfaces e elementos visuais", "Analista — pesquisa e organiza informações")) { role ->
            Surface(color = Card, shape = RoundedCornerShape(13.dp), modifier = Modifier.fillMaxWidth()) {
                Text(role, color = Color.White, fontSize = 12.sp, modifier = Modifier.padding(14.dp))
            }
        }
        item {
            Button(onClick = {}, enabled = false, modifier = Modifier.fillMaxWidth()) { Text("Consiga sua Equipe") }
            Text("A Equipe exige plano pago e agentes reais. Contratação e pagamentos ainda não estão disponíveis.", color = Muted, fontSize = 10.sp)
        }
    }
}

@Composable
private fun OfficeDesk(role: String, task: String) {
    Surface(color = Card, shape = RoundedCornerShape(12.dp), modifier = Modifier.width(92.dp)) {
        Column(Modifier.padding(vertical = 13.dp, horizontal = 5.dp), horizontalAlignment = Alignment.CenterHorizontally) {
            Text("●", color = Purple, fontSize = 25.sp)
            Text(role, color = Color.White, fontWeight = FontWeight.Bold, fontSize = 10.sp)
            Text(task, color = Muted, fontSize = 9.sp)
            Spacer(Modifier.height(6.dp))
            Box(Modifier.fillMaxWidth().height(5.dp).background(Color(0xFF59447D), RoundedCornerShape(5.dp)))
        }
    }
}

@Composable
private fun PaymentsScreen() {
    LazyColumn(Modifier.fillMaxSize().padding(18.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
        item {
            Text("Planos e pagamentos", color = Color.White, fontSize = 23.sp, fontWeight = FontWeight.Bold)
            Text("Prévia dos planos planejados. Nenhuma cobrança está habilitada.", color = Muted, fontSize = 12.sp)
        }
        item { PlanCard("Grátis", "R$ 0,00", "100 créditos por 24 horas", listOf("Acesso às funções gratuitas disponíveis", "Personalização de cores"), false) }
        item { PlanCard("Plus", "R$ 29,90", "10.000 créditos", listOf("Mais créditos para uso do Liman Coach", "Recursos Plus quando liberados"), true) }
        item { PlanCard("Pro", "R$ 19,90", "1.000 créditos", listOf("Recursos Pro quando liberados", "Equipe após implementação"), false) }
        item {
            Surface(color = Panel, shape = RoundedCornerShape(14.dp), modifier = Modifier.fillMaxWidth()) {
                Text("Valores e quantidades exibidos são uma prévia da proposta e precisam de confirmação comercial e jurídica antes de qualquer oferta. Os botões de pagamento permanecem bloqueados.", color = Muted, fontSize = 11.sp, modifier = Modifier.padding(14.dp))
            }
        }
    }
}

@Composable
private fun PlanCard(name: String, price: String, credits: String, features: List<String>, highlighted: Boolean) {
    Surface(
        color = Card, shape = RoundedCornerShape(17.dp), modifier = Modifier.fillMaxWidth()
            .border(if (highlighted) 1.dp else 0.dp, if (highlighted) Purple else Color.Transparent, RoundedCornerShape(17.dp))
    ) {
        Column(Modifier.padding(16.dp)) {
            Text(name.uppercase(), color = Purple, fontSize = 10.sp, fontWeight = FontWeight.Bold, letterSpacing = 1.2.sp)
            Row(verticalAlignment = Alignment.Bottom) {
                Text(price, color = Color.White, fontSize = 25.sp, fontWeight = FontWeight.Bold)
                Spacer(Modifier.width(9.dp))
                Text(credits, color = Muted, fontSize = 11.sp)
            }
            features.forEach { Text("• $it", color = Muted, fontSize = 11.sp, modifier = Modifier.padding(top = 5.dp)) }
            Spacer(Modifier.height(10.dp))
            OutlinedButton(onClick = {}, enabled = false, modifier = Modifier.fillMaxWidth()) { Text("Pagamento indisponível") }
        }
    }
}

@Composable
private fun CodesScreen() {
    Column(Modifier.fillMaxSize().padding(18.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
        Text("Meus códigos", color = Color.White, fontSize = 23.sp, fontWeight = FontWeight.Bold)
        Text("Os códigos serão gerados e validados pelo servidor, nunca pelo próprio celular.", color = Muted, fontSize = 12.sp)
        Surface(color = Card, shape = RoundedCornerShape(17.dp), modifier = Modifier.fillMaxWidth()) {
            Column(Modifier.padding(16.dp)) {
                Text("CÓDIGO DE 10 CARACTERES", color = Purple, fontSize = 10.sp, fontWeight = FontWeight.Bold)
                Spacer(Modifier.height(8.dp))
                OutlinedTextField(
                    value = "— — — — — — — — — —", onValueChange = {}, readOnly = true,
                    modifier = Modifier.fillMaxWidth(), colors = inputColors()
                )
                Spacer(Modifier.height(10.dp))
                Button(onClick = {}, enabled = false, modifier = Modifier.fillMaxWidth()) { Text("Gerar meu código") }
                Text("Geração indisponível: falta conectar pagamentos, cálculo de créditos e serviço seguro de códigos.", color = Muted, fontSize = 10.sp)
            }
        }
        Surface(color = Panel, shape = RoundedCornerShape(15.dp), modifier = Modifier.fillMaxWidth()) {
            Column(Modifier.padding(14.dp)) {
                Text("Como funcionará", color = Color.White, fontWeight = FontWeight.Bold)
                Text("1. O servidor confirma a compra ou o saldo autorizado.\n2. Calcula os créditos conforme a regra comercial aprovada.\n3. Gera um código aleatório de 10 caracteres.\n4. O servidor valida o código e controla uso e validade.", color = Muted, fontSize = 11.sp)
            }
        }
    }
}

@Composable
private fun LibraryScreen(demoMode: Boolean) {
    Column(Modifier.fillMaxSize().padding(18.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
        Text("Biblioteca", color = Color.White, fontSize = 23.sp, fontWeight = FontWeight.Bold)
        Text("Projetos, arquivos e conversas que você decidir guardar.", color = Muted, fontSize = 12.sp)
        Surface(color = Card, shape = RoundedCornerShape(18.dp), modifier = Modifier.fillMaxWidth()) {
            Column(Modifier.padding(20.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                Text("▣", color = Purple, fontSize = 38.sp)
                Text("Sua biblioteca está vazia", color = Color.White, fontWeight = FontWeight.Bold)
                Text(if (demoMode) "O modo de demonstração não salva dados." else "Quando a conta e a sincronização estiverem conectadas, seus itens aparecerão aqui.", color = Muted, fontSize = 11.sp)
            }
        }
    }
}

@Composable
private fun SettingsScreen(email: String, demoMode: Boolean, onLegal: (String) -> Unit, onLogout: () -> Unit) {
    LazyColumn(Modifier.fillMaxSize().padding(18.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
        item {
            Text("Perfil e configurações", color = Color.White, fontSize = 23.sp, fontWeight = FontWeight.Bold)
            Text(if (demoMode) "Modo de demonstração" else email.ifBlank { "Conta Liman" }, color = Muted, fontSize = 12.sp)
        }
        item { SettingsRow("Tema do aplicativo", "Violeta — opções de aparência em desenvolvimento") }
        item { SettingsRow("Conta", "Login por e-mail com código de seis dígitos — aguardando servidor") }
        item { SettingsRow("Segurança", "Códigos de acesso devem ser validados pelo servidor") }
        item {
            OutlinedButton(onClick = { onLegal("Termos") }, modifier = Modifier.fillMaxWidth()) { Text("Termos de Uso e responsabilidade") }
            OutlinedButton(onClick = { onLegal("Privacidade") }, modifier = Modifier.fillMaxWidth()) { Text("Política de privacidade") }
            Button(onClick = onLogout, modifier = Modifier.fillMaxWidth()) { Text("Sair da conta") }
        }
    }
}

@Composable
private fun SettingsRow(title: String, detail: String) {
    Surface(color = Card, shape = RoundedCornerShape(14.dp), modifier = Modifier.fillMaxWidth()) {
        Column(Modifier.padding(14.dp)) {
            Text(title, color = Color.White, fontWeight = FontWeight.Bold, fontSize = 13.sp)
            Text(detail, color = Muted, fontSize = 10.sp)
        }
    }
}

@Composable
private fun LegalScreen(title: String) {
    val privacy = title == "Política de privacidade"
    val sections = if (privacy) listOf(
        "Estado do documento" to "Este é um texto preliminar de transparência para a versão de desenvolvimento. Não deve ser usado como política final antes de confirmar o responsável pelo serviço, os servidores, os dados tratados e os fornecedores.",
        "Dados e finalidade" to "O serviço pretende usar o endereço de e-mail para autenticação e os dados necessários para manter a conta. Conteúdos enviados à IA poderão ser processados pelo servidor do Liman Coach quando essa função existir. A coleta real ainda precisa ser definida e documentada.",
        "Compartilhamento e retenção" to "Nenhum compartilhamento, prazo de retenção ou fornecedor deve ser presumido. Antes do lançamento, o responsável deverá identificar os operadores, locais de armazenamento, períodos de retenção e procedimentos de exclusão.",
        "Direitos do titular" to "O usuário deverá receber canal para solicitar confirmação, acesso, correção e demais direitos previstos na LGPD. O canal de contato do controlador ainda precisa ser preenchido.",
        "Proteção de menores" to "O produto deverá adotar medidas adequadas à proteção de crianças e adolescentes e definir regras de acesso compatíveis com a legislação aplicável."
    ) else listOf(
        "Estado do documento" to "Este documento apresenta condições gerais de uso da versão de testes do Liman Code. Antes de sua publicação definitiva, deverão ser identificados o fornecedor e os canais de atendimento, além de realizada revisão jurídica considerando os serviços efetivamente disponibilizados.",
        "Descrição do serviço" to "O Liman Code está em desenvolvimento. Telas marcadas como indisponíveis, prévias ou planejadas não constituem oferta de serviço ativo. O Liman Coach só será anunciado como modelo próprio treinado após comprovação técnica do treinamento, avaliação e integração.",
        "Uso responsável da IA" to "Respostas automatizadas podem conter erros, omissões ou informações desatualizadas. O usuário deve verificar informações importantes e não tratar respostas como substitutas de profissionais qualificados. O sistema deverá aplicar limites de segurança e não prometer execução de ações que não realizou.",
        "Conta e segurança" to "O acesso por e-mail deverá depender de código temporário emitido e validado pelo servidor. O código deverá expirar em 15 minutos, ser de uso controlado e nunca ser gerado ou validado apenas no aplicativo. Esse fluxo ainda não está ativo.",
        "Fase de testes e pagamentos" to "O Liman Code encontra-se em fase de desenvolvimento e avaliação. Nesta versão, os recursos de pagamento e contratação estão desativados; não realize transferências ou pagamentos para obter funcionalidades exibidas como planejadas. Se identificar uma cobrança que não reconhece, procure imediatamente o canal de atendimento que vier a ser informado pelo fornecedor e o meio de pagamento utilizado. As solicitações serão analisadas conforme os fatos e a legislação aplicável, sem prejuízo dos direitos do consumidor.",
        "Planos, créditos e códigos" to "Planos, créditos e códigos somente poderão ser contratados ou utilizados quando os respectivos serviços estiverem disponíveis, com preços, condições, validade, cancelamento e suporte informados previamente. Nenhuma disposição destes termos elimina direitos assegurados pela legislação brasileira.",
        "Limites e direitos" to "Nada nestes termos exclui direitos assegurados pela legislação brasileira nem afasta responsabilidades que não possam ser legalmente limitadas. O fornecedor deverá manter canal de atendimento e explicar as limitações reais do produto."
    )

    LazyColumn(Modifier.fillMaxSize().padding(18.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
        item {
            Text(title, color = Color.White, fontSize = 22.sp, fontWeight = FontWeight.Bold)
            Text("Documento preliminar • versão de desenvolvimento", color = Color(0xFFFFD28A), fontSize = 11.sp)
        }
        items(sections) { section ->
            Surface(color = Card, shape = RoundedCornerShape(14.dp), modifier = Modifier.fillMaxWidth()) {
                Column(Modifier.padding(14.dp)) {
                    Text(section.first, color = Color.White, fontWeight = FontWeight.Bold, fontSize = 13.sp)
                    Spacer(Modifier.height(5.dp))
                    Text(section.second, color = Muted, fontSize = 11.sp)
                }
            }
        }
        item {
            Text(
                "Base legal a considerar na revisão: LGPD (Lei 13.709/2018), Código de Defesa do Consumidor (Lei 8.078/1990), Marco Civil da Internet (Lei 12.965/2014) e Estatuto Digital da Criança e do Adolescente (Lei 15.211/2025). A aplicação concreta depende da operação real.",
                color = Muted, fontSize = 10.sp
            )
            Text("Antes de publicar ou cobrar, este documento deve ser completado e revisado por profissional jurídico no Brasil e pelo responsável adulto pela atividade.", color = Color(0xFFFFD28A), fontSize = 10.sp)
        }
    }
}

@Composable
private fun inputColors() = OutlinedTextFieldDefaults.colors(
    focusedTextColor = Color.White, unfocusedTextColor = Color.White,
    disabledTextColor = Muted, focusedBorderColor = Purple,
    unfocusedBorderColor = Border, disabledBorderColor = Border,
    focusedLabelColor = Purple, unfocusedLabelColor = Muted,
    cursorColor = Purple
)
