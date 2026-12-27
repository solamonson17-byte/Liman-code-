package com.liman.aicode

import android.content.Intent
import android.Manifest
import android.content.pm.PackageManager
import android.speech.RecognizerIntent
import android.speech.tts.TextToSpeech
import java.util.Locale
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import android.net.Uri
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.background
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.PasswordVisualTransformation
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import coil.compose.AsyncImage
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import java.util.UUID
import org.json.JSONArray
import org.json.JSONObject
import java.net.HttpURLConnection
import java.net.URL
import kotlin.concurrent.thread

private val Purple = Color(0xFFB56CFF)
private val Bg = Color(0xFF0D0914)
private val Panel = Color(0xFF21152E)
private val Muted = Color(0xFFBDB0CA)
private const val REPO_URL = "https://github.com/solamonson17-byte/Liman-code-/releases"
private const val APPWRITE_ENDPOINT = "https://nyc.cloud.appwrite.io/v1"
private const val APPWRITE_PROJECT_ID = "6b280e3100091204f72d"
private const val APPWRITE_PLATFORM = "com.liman.aicode"
private const val LIMAN_HERO_IMAGE = "__LIMAN_HERO__"
private const val LIMAN_PROJECT_IMAGE = "__LIMAN_PROJECTS__"
private const val LIMAN_TEAM_IMAGE = "__LIMAN_TEAM__"

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent { MaterialTheme(colorScheme = darkColorScheme(primary = Purple, background = Bg, surface = Panel)) { LimanApp() } }
    }
}

@Composable
private fun LimanApp() {
    val context = LocalContext.current
    val prefs = remember { context.getSharedPreferences("liman_android", 0) }
    var authenticated by remember { mutableStateOf(false) }
    var authChecking by remember { mutableStateOf(true) }
    var authEmail by remember { mutableStateOf("") }
    var authCode by remember { mutableStateOf("") }
    var authError by remember { mutableStateOf("") }
    var authBusy by remember { mutableStateOf(false) }
    var authStep by remember { mutableIntStateOf(0) }
    var pendingUserId by remember { mutableStateOf("") }
    var authCookie by remember { mutableStateOf(prefs.getString("appwrite_cookie", "") ?: "") }
    var accountEmail by remember { mutableStateOf("") }
    var page by remember { mutableStateOf("Início") }
    var prompt by remember { mutableStateOf("") }
    var code by remember { mutableStateOf("") }
    var output by remember { mutableStateOf("") }
    var busy by remember { mutableStateOf(false) }
    var status by remember { mutableStateOf("Pronto") }
    var history by remember { mutableStateOf(loadHistory(prefs)) }
    var qwenUrl by remember { mutableStateOf(prefs.getString("qwen_url", "") ?: "") }
    var qwenModel by remember { mutableStateOf(prefs.getString("qwen_model", "qwen") ?: "qwen") }
    var deepUrl by remember { mutableStateOf(prefs.getString("deep_url", "") ?: "") }
    var deepModel by remember { mutableStateOf(prefs.getString("deep_model", "deepseek") ?: "deepseek") }
    var qwenKey by remember { mutableStateOf("") }
    var deepKey by remember { mutableStateOf("") }
    var showQwenKey by remember { mutableStateOf(false) }
    var showDeepKey by remember { mutableStateOf(false) }
    var speechPurpose by remember { mutableStateOf("text") }
    var voiceReplyEnabled by remember { mutableStateOf(false) }
    LaunchedEffect(Unit) {
        if (authCookie.isBlank()) {
            authChecking = false
        } else {
            val response = withContext(Dispatchers.IO) { appwriteRequest("GET", "/account", cookie = authCookie) }
            if (response.status in 200..299) {
                val user = JSONObject(response.body)
                accountEmail = user.optString("email")
                authenticated = true
            } else {
                prefs.edit().remove("appwrite_cookie").apply()
                authCookie = ""
            }
            authChecking = false
        }
    }

    fun sendLoginCode() {
        val email = authEmail.trim()
        if (!email.matches(Regex("^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$"))) {
            authError = "Digite um endereço de e-mail válido."
            return
        }
        authBusy = true
        authError = "Enviando o código para seu e-mail..."
        thread {
            val response = try {
                appwriteRequest("POST", "/account/tokens/email",
                    JSONObject().put("userId", UUID.randomUUID().toString()).put("email", email))
            } catch (e: Exception) {
                AppwriteHttpResult(0, e.message ?: "Falha de conexão", "")
            }
            (context as? ComponentActivity)?.runOnUiThread {
                if (response.status in 200..299) {
                    val token = JSONObject(response.body)
                    pendingUserId = token.optString("userId", token.optString("$" + "id"))
                    authStep = if (pendingUserId.isNotBlank()) 1 else 0
                    authError = if (pendingUserId.isNotBlank()) "Código enviado. Confira sua caixa de entrada e o spam."
                        else "O serviço não retornou o identificador do código. Tente novamente."
                } else {
                    authError = "Não foi possível enviar o código: " + appwriteMessage(response.body) + " (HTTP " + response.status + ")."
                }
                authBusy = false
            }
        }
    }

    fun confirmLoginCode() {
        val codeValue = authCode.trim()
        if (pendingUserId.isBlank()) { authError = "Digite seu e-mail e solicite o código primeiro."; return }
        if (!codeValue.matches(Regex("^\\d{6}$"))) { authError = "Digite os seis números recebidos por e-mail."; return }
        authBusy = true
        authError = "Confirmando seu acesso..."
        thread {
            val session = try {
                appwriteRequest("POST", "/account/sessions/token",
                    JSONObject().put("userId", pendingUserId).put("secret", codeValue))
            } catch (e: Exception) {
                AppwriteHttpResult(0, e.message ?: "Falha de conexão", "")
            }
            val cookie = session.cookie
            val userResponse = if (session.status in 200..299 && cookie.isNotBlank()) {
                try { appwriteRequest("GET", "/account", cookie = cookie) }
                catch (e: Exception) { AppwriteHttpResult(0, e.message ?: "Falha ao consultar a conta", "") }
            } else session
            (context as? ComponentActivity)?.runOnUiThread {
                if (session.status in 200..299 && cookie.isNotBlank() && userResponse.status in 200..299) {
                    val user = JSONObject(userResponse.body)
                    authCookie = cookie
                    accountEmail = user.optString("email", authEmail.trim())
                    prefs.edit().putString("appwrite_cookie", cookie).apply()
                    authenticated = true
                    authError = ""
                    authCode = ""
                    pendingUserId = ""
                    authStep = 0
                } else {
                    authError = "Não foi possível confirmar o código: " + appwriteMessage(userResponse.body) + " (HTTP " + userResponse.status + "). Confira os seis dígitos e tente novamente."
                }
                authBusy = false
            }
        }
    }

    fun logout() {
        if (authCookie.isNotBlank()) thread {
            try { appwriteRequest("DELETE", "/account/sessions/current", cookie = authCookie) } catch (_: Exception) {}
        }
        prefs.edit().remove("appwrite_cookie").apply()
        authCookie = ""
        authenticated = false
        accountEmail = ""
        authEmail = ""
        authCode = ""
        authStep = 0
        pendingUserId = ""
        page = "Início"
    }

    val speechEngine = remember { TextToSpeech(context, null) }
    DisposableEffect(speechEngine) {
        speechEngine.language = Locale("pt", "BR")
        onDispose { speechEngine.stop(); speechEngine.shutdown() }
    }

    fun saveEntry(title: String, result: String) {
        val updated = (listOf("$title\n\n$result") + history).take(30)
        history = updated
        prefs.edit().putString("history", JSONArray(updated).toString()).apply()
    }

    fun askAi(isReview: Boolean, spokenInput: String? = null) {
        if (busy) return
        val input = spokenInput?.trim()?.takeIf { it.isNotBlank() } ?: if (isReview) code.trim() else prompt.trim()
        if (input.isBlank()) { output = if (isReview) "Cole um código para revisar." else "Descreva o projeto que deseja criar."; return }
        val endpoint = if (isReview) deepUrl.trim() else qwenUrl.trim()
        val model = if (isReview) deepModel.trim() else qwenModel.trim()
        val key = if (isReview) deepKey else qwenKey
        if (endpoint.isBlank() || model.isBlank()) {
            output = "Configure o endereço do serviço e o nome do modelo em Configurações antes de usar esta função."
            page = "Configurações"
            return
        }
        busy = true
        status = "Conectando..."
        output = "Aguarde. Enviando sua solicitação..."
        thread {
            val answer = try {
                requestChat(endpoint, model, key, if (isReview)
                    "Você é um revisor de código cuidadoso. Analise o código, explique bugs, riscos e melhorias. Não afirme que executou testes se não executou."
                else
                    "Você é um engenheiro de software experiente. Ajude a planejar e implementar o projeto. Forneça código claro e instruções passo a passo.",
                    input)
            } catch (e: Exception) {
                "Não foi possível conectar: ${e.message ?: "erro desconhecido"}.\n\nConfira a internet, o endereço HTTPS, o modelo e a chave de acesso nas Configurações."
            }
            (context as? ComponentActivity)?.runOnUiThread {
                output = answer
                if (voiceReplyEnabled && !answer.startsWith("Não foi possível conectar")) {
                    speechEngine.speak(answer, TextToSpeech.QUEUE_FLUSH, null, "liman_voice_reply")
                }
                voiceReplyEnabled = false
                busy = false
                status = if (answer.startsWith("Não foi possível conectar")) "Falha na conexão" else "Concluído"
                if (!answer.startsWith("Não foi possível conectar")) saveEntry(if (isReview) "Revisão de código" else "Projeto: ${input.take(70)}", answer)
            }
        }
    }

    val speechLauncher = rememberLauncherForActivityResult(ActivityResultContracts.StartActivityForResult()) { result ->
        if (result.resultCode == android.app.Activity.RESULT_OK) {
            val spoken = result.data?.getStringArrayListExtra(RecognizerIntent.EXTRA_RESULTS)?.firstOrNull().orEmpty()
            if (spoken.isNotBlank()) {
                if (speechPurpose == "voice") {
                    voiceReplyEnabled = true
                    askAi(false, spoken)
                } else {
                    prompt = spoken
                    output = "Voz convertida em texto. Revise a mensagem e toque em Gerar com Qwen."
                }
            }
        }
    }
    val audioPermissionLauncher = rememberLauncherForActivityResult(ActivityResultContracts.RequestPermission()) { granted ->
        if (granted) {
            val intent = Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH).apply {
                putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM)
                putExtra(RecognizerIntent.EXTRA_LANGUAGE, "pt-BR")
                putExtra(RecognizerIntent.EXTRA_PROMPT, if (speechPurpose == "voice") "Fale com o Liman Code" else "Dite sua mensagem")
            }
            speechLauncher.launch(intent)
        } else {
            output = "Permissão de microfone negada. Ative o microfone nas configurações do Android para usar a voz."
        }
    }
    fun startSpeech(purpose: String) {
        speechPurpose = purpose
        if (context.checkSelfPermission(Manifest.permission.RECORD_AUDIO) == PackageManager.PERMISSION_GRANTED) {
            val intent = Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH).apply {
                putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM)
                putExtra(RecognizerIntent.EXTRA_LANGUAGE, "pt-BR")
                putExtra(RecognizerIntent.EXTRA_PROMPT, if (purpose == "voice") "Fale com o Liman Code" else "Dite sua mensagem")
            }
            speechLauncher.launch(intent)
        } else {
            audioPermissionLauncher.launch(Manifest.permission.RECORD_AUDIO)
        }
    }

    Surface(Modifier.fillMaxSize(), color = Bg) {
        if (!authenticated) {
            WelcomeLoginScreen(
                loading = authChecking || authBusy,
                email = authEmail,
                onEmailChange = { value ->
                    authEmail = value
                    if (authStep != 0) { authStep = 0; pendingUserId = ""; authCode = "" }
                },
                code = authCode,
                onCodeChange = { authCode = it.filter(Char::isDigit).take(6) },
                step = authStep,
                error = authError,
                onSendCode = { sendLoginCode() },
                onConfirmCode = { confirmLoginCode() }
            )
        } else {
        Column(Modifier.fillMaxSize()) {
            Column(Modifier.fillMaxWidth().background(Color(0xFF171020)).padding(horizontal = 18.dp, vertical = 14.dp)) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Text("♛", color = Purple, fontSize = 30.sp)
                    Spacer(Modifier.width(10.dp))
                    Column(Modifier.weight(1f)) {
                        Text("LIMAN AI CODE", color = Color.White, fontSize = 19.sp, fontWeight = FontWeight.Black)
                        Text("ANDROID • BETA", color = Muted, fontSize = 10.sp, letterSpacing = 2.sp)
                    }
                    Text(status, color = if (busy) Color(0xFFFFD27D) else Purple, fontSize = 11.sp)
                }
            }
            when (page) {
                "Início" -> HomeScreen(onNavigate = { page = it })
                "Criar projeto" -> {
                    ToolScreen("Criar projeto", "Descreva o aplicativo, site, jogo ou programa que deseja criar.", prompt, { prompt = it }, output, busy, "Gerar com Qwen", onSpeakToText = { startSpeech("text") }, onVoiceConversation = { startSpeech("voice") }) { askAi(false) }
                }
                "Revisar código" -> {
                    ToolScreen("Revisar código", "Cole abaixo o código que deseja analisar.", code, { code = it }, output, busy, "Revisar com DeepSeek") { askAi(true) }
                }
                "Histórico" -> HistoryScreen(history, onClear = { history = emptyList(); prefs.edit().remove("history").apply() })
                "Configurações" -> SettingsScreen(
                    qwenUrl, { qwenUrl = it }, qwenModel, { qwenModel = it }, qwenKey, { qwenKey = it },
                    deepUrl, { deepUrl = it }, deepModel, { deepModel = it }, deepKey, { deepKey = it },
                    onSave = {
                        prefs.edit().putString("qwen_url", qwenUrl).putString("qwen_model", qwenModel)
                            .putString("deep_url", deepUrl).putString("deep_model", deepModel).apply()
                        status = "Configurações salvas"
                    }
                )
                "Atualizações" -> UpdatesScreen { context.startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(REPO_URL))) }
            }
            Spacer(Modifier.weight(1f))
            NavigationBar(containerColor = Color(0xFF171020)) {
                listOf("Início", "Criar projeto", "Revisar código", "Histórico", "Configurações").forEach { item ->
                    NavigationBarItem(selected = page == item, onClick = { page = item },
                        icon = { Text(when(item) { "Início" -> "⌂"; "Criar projeto" -> "+"; "Revisar código" -> "✓"; "Histórico" -> "▤"; else -> "⚙" }, fontSize = 17.sp) },
                        label = { Text(when(item) { "Criar projeto" -> "Criar"; "Revisar código" -> "Revisar"; "Configurações" -> "Ajustes"; else -> item }, fontSize = 9.sp) },
                        colors = NavigationBarItemDefaults.colors(selectedIconColor = Purple, selectedTextColor = Purple, indicatorColor = Panel, unselectedTextColor = Muted, unselectedIconColor = Muted))
                }
            }
        }
        }
    }
}

@Composable
private fun WelcomeLoginScreen(
    loading: Boolean,
    email: String,
    onEmailChange: (String) -> Unit,
    code: String,
    onCodeChange: (String) -> Unit,
    step: Int,
    error: String,
    onSendCode: () -> Unit,
    onConfirmCode: () -> Unit
) {
    Column(
        Modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(18.dp),
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
            Text("✦", color = Purple, fontSize = 30.sp)
            Spacer(Modifier.width(10.dp))
            Column {
                Text("LIMAN CODE", color = Color.White, fontWeight = FontWeight.Black, letterSpacing = 2.sp)
                Text("SEU ESPAÇO DE CRIAÇÃO COM IA", color = Muted, fontSize = 9.sp, letterSpacing = 1.sp)
            }
        }
        Spacer(Modifier.height(20.dp))
        AsyncImage(model = LIMAN_HERO_IMAGE, contentDescription = "Ambiente tecnológico Liman Code",
            modifier = Modifier.fillMaxWidth().height(190.dp), contentScale = ContentScale.Crop)
        Spacer(Modifier.height(18.dp))
        Text("Bem-vindo ao Liman Code", color = Color.White, fontSize = 27.sp, fontWeight = FontWeight.Bold)
        Text("Transforme suas ideias em projetos com a ajuda da inteligência artificial.",
            color = Muted, fontSize = 13.sp)
        Spacer(Modifier.height(20.dp))
        FeatureWelcomeCard("Criar projetos", "Descreva o que deseja desenvolver e receba ajuda para começar.", LIMAN_PROJECT_IMAGE)
        Spacer(Modifier.height(10.dp))
        FeatureWelcomeCard("Equipe de IA", "Designer, Pesquisador e Programador: funções diferentes em evolução.", LIMAN_TEAM_IMAGE)
        Spacer(Modifier.height(10.dp))
        FeatureWelcomeCard("Revisar e organizar", "Analise código, acompanhe melhorias e consulte seu histórico na conta.")
        Spacer(Modifier.height(24.dp))
        Surface(color = Panel, shape = RoundedCornerShape(20.dp), modifier = Modifier.fillMaxWidth()) {
            Column(Modifier.padding(18.dp)) {
                Text("Fazer login", color = Color.White, fontSize = 22.sp, fontWeight = FontWeight.Bold)
                Text("Digite seu e-mail. Enviaremos um código de seis dígitos.", color = Muted, fontSize = 12.sp)
                Spacer(Modifier.height(12.dp))
                OutlinedTextField(value = email, onValueChange = onEmailChange, modifier = Modifier.fillMaxWidth(),
                    enabled = !loading, singleLine = true, label = { Text("Seu e-mail") },
                    keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Email), colors = fieldColors())
                if (step == 0) {
                    Spacer(Modifier.height(8.dp))
                    Button(onClick = onSendCode, enabled = !loading, modifier = Modifier.fillMaxWidth().height(50.dp),
                        colors = ButtonDefaults.buttonColors(containerColor = Color(0xFF713BD1))) {
                        Text(if (loading) "Aguarde..." else "Enviar código de acesso")
                    }
                } else {
                    Spacer(Modifier.height(8.dp))
                    OutlinedTextField(value = code, onValueChange = onCodeChange, modifier = Modifier.fillMaxWidth(),
                        enabled = !loading, singleLine = true, label = { Text("Código de 6 dígitos") },
                        keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number), colors = fieldColors())
                    Spacer(Modifier.height(8.dp))
                    Button(onClick = onConfirmCode, enabled = !loading, modifier = Modifier.fillMaxWidth().height(50.dp),
                        colors = ButtonDefaults.buttonColors(containerColor = Color(0xFF713BD1))) {
                        Text(if (loading) "Confirmando..." else "Confirmar e entrar")
                    }
                }
                if (error.isNotBlank()) {
                    Spacer(Modifier.height(10.dp))
                    Text(error, color = if (error.contains("Não foi possível")) Color(0xFFFFB4AB) else Muted, fontSize = 11.sp)
                }
                Spacer(Modifier.height(6.dp))
                Text("O código expira em 15 minutos e só pode ser usado uma vez.", color = Muted, fontSize = 10.sp)
            }
        }
        Spacer(Modifier.height(20.dp))
        Text("Liman Code • Windows e Android", color = Muted, fontSize = 10.sp)
    }
}

@Composable
private fun FeatureWelcomeCard(title: String, description: String, image: String? = null) {
    Surface(color = Panel, shape = RoundedCornerShape(16.dp), modifier = Modifier.fillMaxWidth()) {
        Row(Modifier.padding(12.dp), verticalAlignment = Alignment.CenterVertically) {
            if (image != null) {
                AsyncImage(model = image, contentDescription = title,
                    modifier = Modifier.size(width = 104.dp, height = 76.dp), contentScale = ContentScale.Crop)
            } else {
                Box(Modifier.size(104.dp, 76.dp).background(Color(0xFF34204C), RoundedCornerShape(10.dp)),
                    contentAlignment = Alignment.Center) { Text("⌘", color = Purple, fontSize = 32.sp) }
            }
            Spacer(Modifier.width(12.dp))
            Column(Modifier.weight(1f)) {
                Text(title, color = Color.White, fontWeight = FontWeight.Bold, fontSize = 14.sp)
                Text(description, color = Muted, fontSize = 11.sp)
            }
        }
    }
}

@Composable
private fun HomeScreen(onNavigate: (String) -> Unit) {
    Column(Modifier.fillMaxSize().padding(20.dp), horizontalAlignment = Alignment.CenterHorizontally) {
        Spacer(Modifier.height(20.dp))
        Text("♛", color = Purple, fontSize = 64.sp)
        Text("Bem-vindo!", color = Color.White, fontSize = 29.sp, fontWeight = FontWeight.Bold)
        Text("Seu espaço para criar software com IA", color = Muted, fontSize = 13.sp)
        Spacer(Modifier.height(24.dp))
        InfoCard("QWEN", "IA principal • criação de projetos")
        Spacer(Modifier.height(10.dp))
        InfoCard("DEEPSEEK", "IA revisora • análise e melhorias")
        Spacer(Modifier.height(22.dp))
        Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            HomeTile("＋", "Criar projeto", Modifier.weight(1f)) { onNavigate("Criar projeto") }
            HomeTile("✓", "Revisar código", Modifier.weight(1f)) { onNavigate("Revisar código") }
        }
        Spacer(Modifier.height(10.dp))
        Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
            HomeTile("▤", "Histórico", Modifier.weight(1f)) { onNavigate("Histórico") }
            HomeTile("⚙", "Configurações", Modifier.weight(1f)) { onNavigate("Configurações") }
        }
        Spacer(Modifier.height(18.dp))
        Text("Configure os serviços de IA para começar.", color = Muted, fontSize = 12.sp)
        Text("Criador: Solano Machado Monson", color = Color.Gray, fontSize = 11.sp)
    }
}

@Composable
private fun InfoCard(title: String, subtitle: String) {
    Surface(color = Panel, shape = RoundedCornerShape(18.dp), modifier = Modifier.fillMaxWidth()) {
        Column(Modifier.padding(15.dp)) {
            Text(title, color = Purple, fontWeight = FontWeight.Bold, fontSize = 17.sp)
            Text(subtitle, color = Color.White, fontSize = 12.sp)
        }
    }
}

@Composable
private fun HomeTile(symbol: String, title: String, modifier: Modifier, onClick: () -> Unit) {
    Card(onClick = onClick, modifier = modifier.height(100.dp), colors = CardDefaults.cardColors(containerColor = Panel), shape = RoundedCornerShape(18.dp)) {
        Column(Modifier.fillMaxSize().padding(12.dp), verticalArrangement = Arrangement.Center, horizontalAlignment = Alignment.CenterHorizontally) {
            Text(symbol, color = Purple, fontSize = 25.sp)
            Text(title, color = Color.White, fontWeight = FontWeight.SemiBold, fontSize = 12.sp)
        }
    }
}

@Composable
private fun ToolScreen(title: String, hint: String, value: String, onValue: (String) -> Unit, output: String, busy: Boolean, action: String, onSpeakToText: (() -> Unit)? = null, onVoiceConversation: (() -> Unit)? = null, onAction: () -> Unit) {
    Column(Modifier.fillMaxSize().padding(16.dp)) {
        Text(title, color = Color.White, fontSize = 23.sp, fontWeight = FontWeight.Bold)
        Text(hint, color = Muted, fontSize = 13.sp)
        Spacer(Modifier.height(12.dp))
        OutlinedTextField(value, onValue, Modifier.fillMaxWidth().weight(0.38f), placeholder = { Text("Escreva, cole ou use o microfone...") },
            colors = fieldColors(), shape = RoundedCornerShape(14.dp))
        if (onSpeakToText != null || onVoiceConversation != null) {
            Spacer(Modifier.height(8.dp))
            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                if (onSpeakToText != null) OutlinedButton(onClick = onSpeakToText, modifier = Modifier.weight(1f)) {
                    Text("🎙 Microfone → texto", fontSize = 11.sp)
                }
                if (onVoiceConversation != null) Button(onClick = onVoiceConversation, modifier = Modifier.weight(1f), colors = ButtonDefaults.buttonColors(containerColor = Color(0xFF713BD1))) {
                    Text("Conversa por voz", fontSize = 11.sp)
                }
            }
            Text("Na conversa por voz, a IA responde automaticamente falando em português.", color = Muted, fontSize = 10.sp)
        }
        Spacer(Modifier.height(10.dp))
        Button(onClick = onAction, enabled = !busy, modifier = Modifier.fillMaxWidth().height(50.dp), colors = ButtonDefaults.buttonColors(containerColor = Color(0xFF713BD1))) {
            Text(if (busy) "Aguarde..." else action, color = Color.White)
        }
        Spacer(Modifier.height(12.dp))
        Text("RESULTADO", color = Purple, fontWeight = FontWeight.Bold, fontSize = 12.sp)
        Surface(Modifier.fillMaxWidth().weight(0.62f), color = Panel, shape = RoundedCornerShape(14.dp)) {
            LazyColumn(Modifier.padding(12.dp)) { item { Text(output.ifBlank { "A resposta da IA aparecerá aqui." }, color = Color.White, fontSize = 13.sp) } }
        }
    }
}

@Composable
private fun HistoryScreen(history: List<String>, onClear: () -> Unit) {
    Column(Modifier.fillMaxSize().padding(16.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Text("Histórico", color = Color.White, fontSize = 23.sp, fontWeight = FontWeight.Bold, modifier = Modifier.weight(1f))
            TextButton(onClick = onClear, enabled = history.isNotEmpty()) { Text("Limpar", color = Purple) }
        }
        if (history.isEmpty()) Text("Seus projetos e revisões salvos aparecerão aqui.", color = Muted)
        else LazyColumn(verticalArrangement = Arrangement.spacedBy(10.dp)) {
            items(history) { entry -> Surface(color = Panel, shape = RoundedCornerShape(14.dp), modifier = Modifier.fillMaxWidth()) { Text(entry, color = Color.White, fontSize = 12.sp, modifier = Modifier.padding(14.dp)) } }
        }
    }
}

@Composable
private fun SettingsScreen(
    qUrl: String, setQUrl: (String) -> Unit, qModel: String, setQModel: (String) -> Unit, qKey: String, setQKey: (String) -> Unit,
    dUrl: String, setDUrl: (String) -> Unit, dModel: String, setDModel: (String) -> Unit, dKey: String, setDKey: (String) -> Unit,
    onSave: () -> Unit
) {
    Column(Modifier.fillMaxSize().padding(16.dp)) {
        Text("Configurações de IA", color = Color.White, fontSize = 23.sp, fontWeight = FontWeight.Bold)
        Text("Use serviços compatíveis com a API de chat OpenAI. Endereço, modelo e chave são fornecidos pelo serviço escolhido.", color = Muted, fontSize = 12.sp)
        Spacer(Modifier.height(12.dp))
        LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp)) {
            item {
                Text("QWEN • IA PRINCIPAL", color = Purple, fontWeight = FontWeight.Bold)
                OutlinedTextField(qUrl, setQUrl, Modifier.fillMaxWidth(), label = { Text("Endereço HTTPS da API") }, placeholder = { Text("https://servidor.com/v1") }, colors = fieldColors())
                OutlinedTextField(qModel, setQModel, Modifier.fillMaxWidth(), label = { Text("Nome do modelo") }, colors = fieldColors())
                OutlinedTextField(qKey, setQKey, Modifier.fillMaxWidth(), label = { Text("Chave (opcional)") }, visualTransformation = PasswordVisualTransformation(), colors = fieldColors())
                Spacer(Modifier.height(16.dp))
                Text("DEEPSEEK • REVISOR", color = Purple, fontWeight = FontWeight.Bold)
                OutlinedTextField(dUrl, setDUrl, Modifier.fillMaxWidth(), label = { Text("Endereço HTTPS da API") }, placeholder = { Text("https://servidor.com/v1") }, colors = fieldColors())
                OutlinedTextField(dModel, setDModel, Modifier.fillMaxWidth(), label = { Text("Nome do modelo") }, colors = fieldColors())
                OutlinedTextField(dKey, setDKey, Modifier.fillMaxWidth(), label = { Text("Chave (opcional)") }, visualTransformation = PasswordVisualTransformation(), colors = fieldColors())
                Spacer(Modifier.height(8.dp))
                Button(onClick = onSave, modifier = Modifier.fillMaxWidth(), colors = ButtonDefaults.buttonColors(containerColor = Color(0xFF713BD1))) { Text("Salvar endereços e modelos") }
                Text("Por segurança, as chaves digitadas ficam somente na memória enquanto o app estiver aberto. Ao fechar o app, será necessário digitá-las novamente. Nunca compartilhe sua chave.", color = Muted, fontSize = 11.sp)
                Spacer(Modifier.height(16.dp))
                Text("A versão Windows usa Ollama local. O Android não consegue acessar o Ollama do PC quando ele está desligado. Para usar IA online, é preciso ter um serviço remoto compatível.", color = Muted, fontSize = 11.sp)
            }
        }
    }
}

@Composable
private fun UpdatesScreen(onOpen: () -> Unit) {
    Column(Modifier.fillMaxSize().padding(20.dp)) {
        Text("Atualizações", color = Color.White, fontSize = 23.sp, fontWeight = FontWeight.Bold)
        Text("Veja as versões publicadas do Liman AI Code no GitHub.", color = Muted)
        Spacer(Modifier.height(18.dp))
        Button(onClick = onOpen, modifier = Modifier.fillMaxWidth(), colors = ButtonDefaults.buttonColors(containerColor = Color(0xFF713BD1))) { Text("Abrir downloads no GitHub") }
        Spacer(Modifier.height(12.dp))
        Text("A versão Android está em desenvolvimento. Só considere uma versão pronta quando o APK for publicado em Releases.", color = Muted, fontSize = 12.sp)
    }
}

@Composable
private fun fieldColors() = OutlinedTextFieldDefaults.colors(
    focusedTextColor = Color.White, unfocusedTextColor = Color.White,
    focusedBorderColor = Purple, unfocusedBorderColor = Color(0xFF65536F),
    focusedLabelColor = Purple, unfocusedLabelColor = Muted,
    cursorColor = Purple
)


private data class AppwriteHttpResult(val status: Int, val body: String, val cookie: String)

private fun appwriteRequest(method: String, path: String, payload: JSONObject? = null, cookie: String? = null): AppwriteHttpResult {
    val connection = (URL(APPWRITE_ENDPOINT + path).openConnection() as HttpURLConnection).apply {
        requestMethod = method
        connectTimeout = 15000
        readTimeout = 20000
        setRequestProperty("X-Appwrite-Project", APPWRITE_PROJECT_ID)
        setRequestProperty("X-Appwrite-Platform", APPWRITE_PLATFORM)
        setRequestProperty("Content-Type", "application/json")
        if (!cookie.isNullOrBlank()) setRequestProperty("Cookie", cookie)
        if (payload != null) doOutput = true
    }
    try {
        if (payload != null) connection.outputStream.use { it.write(payload.toString().toByteArray(Charsets.UTF_8)) }
        val status = connection.responseCode
        val stream = if (status in 200..299) connection.inputStream else connection.errorStream
        val body = stream?.bufferedReader()?.use { it.readText() } ?: ""
        val setCookie = connection.headerFields.entries
            .firstOrNull { it.key?.equals("Set-Cookie", ignoreCase = true) == true }
            ?.value.orEmpty().map { it.substringBefore(';') }.filter { it.contains('=') }.joinToString("; ")
        return AppwriteHttpResult(status, body, setCookie)
    } finally { connection.disconnect() }
}

private fun appwriteMessage(body: String): String {
    return try {
        JSONObject(body).optString("message").ifBlank { "O serviço de login não respondeu corretamente." }
    } catch (_: Exception) {
        body.take(180).ifBlank { "Falha de comunicação com o serviço de login." }
    }
}

private fun loadHistory(prefs: android.content.SharedPreferences): List<String> {
    return try {
        val array = JSONArray(prefs.getString("history", "[]"))
        (0 until array.length()).map { array.getString(it) }
    } catch (_: Exception) { emptyList() }
}

private fun requestChat(base: String, model: String, apiKey: String, system: String, user: String): String {
    val trimmed = base.trim().trimEnd('/')
    val endpoint = if (trimmed.endsWith("/chat/completions")) trimmed else "$trimmed/chat/completions"
    val connection = (URL(endpoint).openConnection() as HttpURLConnection).apply {
        requestMethod = "POST"
        connectTimeout = 20000
        readTimeout = 90000
        doOutput = true
        setRequestProperty("Content-Type", "application/json")
        if (apiKey.isNotBlank()) setRequestProperty("Authorization", "Bearer $apiKey")
    }
    try {
        val body = JSONObject().put("model", model).put("messages", JSONArray()
            .put(JSONObject().put("role", "system").put("content", system))
            .put(JSONObject().put("role", "user").put("content", user))).put("temperature", 0.3)
        connection.outputStream.use { it.write(body.toString().toByteArray(Charsets.UTF_8)) }
        val status = connection.responseCode
        val stream = if (status in 200..299) connection.inputStream else connection.errorStream
        val text = stream.bufferedReader().use { it.readText() }
        if (status !in 200..299) throw IllegalStateException("Servidor respondeu HTTP $status: ${text.take(500)}")
        val json = JSONObject(text)
        return json.getJSONArray("choices").getJSONObject(0).getJSONObject("message").optString("content", "A IA não retornou texto.")
    } finally { connection.disconnect() }
}
