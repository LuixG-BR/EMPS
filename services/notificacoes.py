import logging
import requests

from sqlalchemy.orm import Session

from models.token_notificacao import TokenNotificacao


logger = logging.getLogger(__name__)

EXPO_PUSH_URL = "https://exp.host/--/api/v2/push/send"


def enviar_notificacao_emergencia(
    db: Session,
    paciente,
    status: str
):
    # Busca os tokens ativos vinculados ao usuário do paciente.
    tokens = db.query(TokenNotificacao).filter(
        TokenNotificacao.id_usuario == paciente.id_usuario,
        TokenNotificacao.ativo.is_(True)
    ).all()

    if not tokens:
        logger.warning(
            "[PUSH] Nenhum token ativo para o paciente %s.",
            paciente.id_paciente
        )
        return 0

    mensagens = []

    for token in tokens:
        mensagens.append({
            "to": token.expo_push_token,
            "sound": "default",
            "title": "Emergência identificada - EMPS",
            "body": (
                "O EMPS identificou uma situação que requer atenção. "
                "Abra o aplicativo para consultar o monitoramento."
            ),
            "priority": "high",
            "channelId": "default",
            "data": {
                "tipo": "emergencia",
                "status": status
            }
        })

    enviadas = 0

    # O Expo aceita lotes de até 100 mensagens.
    for inicio in range(0, len(mensagens), 100):
        lote = mensagens[inicio:inicio + 100]

        try:
            resposta = requests.post(
                EXPO_PUSH_URL,
                json=lote,
                headers={
                    "Accept": "application/json",
                    "Content-Type": "application/json"
                },
                timeout=10
            )

            resposta.raise_for_status()

            resultado = resposta.json()
            tickets = resultado.get("data", [])

            if isinstance(tickets, dict):
                tickets = [tickets]

            for token, ticket in zip(
                tokens[inicio:inicio + 100],
                tickets
            ):
                if ticket.get("status") == "ok":
                    enviadas += 1

                elif ticket.get("status") == "error":
                    erro = ticket.get("details", {}).get("error")

                    logger.error(
                        "[PUSH] Erro no envio: %s",
                        ticket
                    )

                    # Desativa tokens de dispositivos não registrados.
                    if erro == "DeviceNotRegistered":
                        token.ativo = False

            if any(
                ticket.get("details", {}).get("error")
                == "DeviceNotRegistered"
                for ticket in tickets
                if ticket.get("status") == "error"
            ):
                db.commit()

        except (requests.RequestException, ValueError):
            logger.exception(
                "[PUSH] Falha na comunicação com o Expo."
            )

    logger.info(
        "[PUSH] Notificações aceitas pelo Expo: %s",
        enviadas
    )

    return enviadas