package com.liman.aicode

import android.speech.tts.TextToSpeech
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import java.util.Locale
import kotlin.concurrent.thread

@Composable
internal fun TeamBossScreen(endpoint: String, model: String, key: String, onBack: () -> Unit, onSettings: () -> Unit) {
    val context = LocalContext.current
    var task by remember { mutableStateOf("") }
    var approved by remember { mutableStateOf(false) }
    var busy by remember { mutableStateOf(false) }
    var results by remember { mutableStateOf(emptyList<Pair<String, String>>()) }
    var status by remember { mutableStateOf("Descreva a tarefa e autorize a equipe.") }
    var ready by remember { mutableStateOf(false) }
    val speech = remember { TextToSpeech(context) { ready = it == TextToSpeech.SUCCESS } }
    DisposableEffect(speech) { onDispose { speech.stop(); speech.shutdown() } }
    val roles = listOf("Designer" to "Proponha a interface e a experiência visual.",
        "Pesquisador" to "Analise requisitos e alternativas. Não invente pesquisas ou fontes.",
        "Programador" to "Proponha a implementação e forneça código quando útil. Não diga que executou testes.")
    Column(Modifier.fillMaxSize().padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
        TextButton(onClick = onBack) { Text("← Início") }
        Text("Modo Chefe", style = MaterialTheme.typography.headlineMedium)
        Text("Designer, Pesquisador e Programador. A equipe só começa após seu OK.")
        if (!approved) {
            OutlinedTextField(value = task, onValueChange = { task = it }, modifier = Modifier.fillMaxWidth(), label = { Text("Qual é a tarefa?") }, minLines = 2)
            Button(enabled = task.isNotBlank() && !busy, onClick = {
                if (endpoint.isBlank() || model.isBlank()) onSettings()
                else { approved = true; status = "Aguardando autorização para gerar as propostas." }
            }) { Text("Preparar pedido") }
        } else if (!busy && results.isEmpty()) {
            Text("Autorizar a equipe a gerar propostas e código para: " + task)
            Row {
                Button(onClick = {
                    busy = true
                    status = "Equipe trabalhando..."
                    val request = task
                    thread {
                        try {
                            val completed = mutableListOf<Pair<String, String>>()
                            for ((role, instruction) in roles) {
                                val prior = completed.joinToString("\n") { it.first + ": " + it.second }
                                val answer = requestChat(endpoint, model, key,
                                    "Você é o " + role + " do Liman Code. " + instruction + " Responda em português. Apenas produza texto, sem executar ações externas.",
                                    "Tarefa: " + request + "\nContribuições anteriores: " + prior)
                                completed.add(role to answer)
                            }
                            (context as? android.app.Activity)?.runOnUiThread {
                                results = completed.toList(); busy = false; status = "Propostas concluídas."
                            }
                        } catch (e: Exception) {
                            (context as? android.app.Activity)?.runOnUiThread {
                                busy = false; approved = false; status = "Falha ao conectar. Confira o serviço em Ajustes."
                            }
                        }
                    }
                }) { Text("OK, pode fazer") }
                TextButton(onClick = { approved = false }) { Text("Ajustar") }
            }
        }
        Text(status, style = MaterialTheme.typography.bodySmall)
        LazyColumn(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(10.dp)) {
            itemsIndexed(results) { index, result ->
                Card(Modifier.fillMaxWidth()) {
                    Column(Modifier.padding(12.dp)) {
                        Text(result.first, style = MaterialTheme.typography.titleMedium)
                        Text(result.second)
                        TextButton(enabled = ready, onClick = {
                            speech.language = Locale("pt", "BR")
                            val voices = speech.voices?.filter { it.locale.language == "pt" }?.sortedBy { it.name }.orEmpty()
                            if (voices.isNotEmpty()) speech.voice = voices[index % voices.size]
                            speech.speak(result.first + ". " + result.second, TextToSpeech.QUEUE_FLUSH, null, "team_" + index)
                        }) { Text("Ouvir " + result.first) }
                    }
                }
            }
        }
        if (results.isNotEmpty() && !busy) TextButton(onClick = { results = emptyList(); approved = false; status = "Pronto para outra tarefa."; task = ""; speech.stop() }) { Text("Nova tarefa") }
    }
}
