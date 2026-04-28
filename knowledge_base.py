"""
Base de conhecimento da Clínica Saúde Plena.
Contém 15 documentos sobre regras, serviços e informações da clínica.
"""

DOCUMENTOS = [
    {
        "id": "doc_001",
        "categoria": "horarios",
        "texto": (
            "Horários de atendimento da Clínica Saúde Plena: "
            "Segunda a sexta-feira das 07h às 19h. "
            "Sábados das 07h às 13h. "
            "Domingos e feriados: apenas urgências das 08h às 12h. "
            "Agendamentos podem ser feitos pelo telefone (11) 3456-7890 ou pelo aplicativo."
        ),
    },
    {
        "id": "doc_002",
        "categoria": "convenios",
        "texto": (
            "Convênios aceitos pela Clínica Saúde Plena: "
            "Unimed, Bradesco Saúde, SulAmérica, Amil, Porto Seguro Saúde, "
            "NotreDame Intermédica, Hapvida, São Francisco Saúde e Cassi. "
            "Atendemos também pacientes particulares com tabela de preços acessível. "
            "Para verificar cobertura do seu plano, entre em contato com a recepção."
        ),
    },
    {
        "id": "doc_003",
        "categoria": "exames_laboratoriais",
        "texto": (
            "Exames laboratoriais disponíveis na Clínica Saúde Plena: "
            "Hemograma completo, glicemia em jejum, colesterol total e frações, "
            "triglicerídeos, ureia, creatinina, TSH, T4 livre, PSA, beta-HCG, "
            "exame de urina tipo I, parasitológico de fezes e cultura com antibiograma. "
            "Resultados disponíveis em até 24 horas para exames de rotina."
        ),
    },
    {
        "id": "doc_004",
        "categoria": "exames_imagem",
        "texto": (
            "Exames de imagem disponíveis na Clínica Saúde Plena: "
            "Raio-X digital, ultrassonografia abdominal, pélvica e obstétrica, "
            "eletrocardiograma (ECG), ecocardiograma e holter 24 horas. "
            "Ressonância magnética e tomografia são realizadas em parceria com o "
            "Hospital Regional, com encaminhamento feito pela clínica."
        ),
    },
    {
        "id": "doc_005",
        "categoria": "especialidades",
        "texto": (
            "Especialidades médicas atendidas na Clínica Saúde Plena: "
            "Clínica Geral, Cardiologia, Endocrinologia, Ginecologia e Obstetrícia, "
            "Pediatria, Ortopedia, Dermatologia, Neurologia, Psiquiatria e Urologia. "
            "Também oferecemos Nutrição, Fisioterapia e Psicologia. "
            "Consultas com especialistas exigem encaminhamento do clínico geral ou pedido do convênio."
        ),
    },
    {
        "id": "doc_006",
        "categoria": "agendamento",
        "texto": (
            "Regras de agendamento de consultas na Clínica Saúde Plena: "
            "O agendamento deve ser feito com no mínimo 24 horas de antecedência. "
            "Cancelamentos devem ser comunicados até 2 horas antes do horário marcado para evitar cobrança. "
            "Pacientes que não comparecerem sem aviso prévio poderão ser cobrados pela consulta. "
            "Retornos têm prazo de 30 dias a partir da primeira consulta e são gratuitos."
        ),
    },
    {
        "id": "doc_007",
        "categoria": "documentos",
        "texto": (
            "Documentos necessários para consulta na Clínica Saúde Plena: "
            "RG ou CPF, carteirinha do convênio (se houver), pedido médico para exames específicos, "
            "e resultados de exames anteriores quando solicitado pelo médico. "
            "Menores de 18 anos devem estar acompanhados de responsável legal com documento de identidade."
        ),
    },
    {
        "id": "doc_008",
        "categoria": "preparos_exames",
        "texto": (
            "Preparo para exames laboratoriais na Clínica Saúde Plena: "
            "Exames de glicemia e colesterol exigem jejum de 12 horas. "
            "Urina tipo I: coletar a primeira urina da manhã no pote fornecido pela clínica. "
            "Ultrassonografia abdominal: jejum de 6 horas e bexiga cheia. "
            "Ultrassonografia pélvica transvaginal: bexiga cheia com 1 litro de água ingerido 1 hora antes."
        ),
    },
    {
        "id": "doc_009",
        "categoria": "vacinas",
        "texto": (
            "Serviço de vacinação da Clínica Saúde Plena: "
            "Aplicamos vacinas para gripe, pneumonia, hepatite A e B, febre amarela, "
            "tétano, varicela e HPV. "
            "A vacina da gripe é gratuita para conveniados Unimed e Bradesco Saúde. "
            "Para vacinas importadas ou especiais, entre em contato com antecedência para verificar disponibilidade."
        ),
    },
    {
        "id": "doc_010",
        "categoria": "urgencia",
        "texto": (
            "Atendimento de urgência na Clínica Saúde Plena: "
            "Disponível de segunda a sexta das 07h às 19h e sábados das 07h às 13h. "
            "Casos de urgência são atendidos por ordem de gravidade, não por ordem de chegada. "
            "Emergências graves (infarto, AVC, fraturas expostas) devem ser encaminhadas ao Pronto-Socorro. "
            "Nosso serviço de urgência atende: febre alta, dores agudas, pequenas lacerações e alergias."
        ),
    },
    {
        "id": "doc_011",
        "categoria": "pagamentos",
        "texto": (
            "Formas de pagamento aceitas na Clínica Saúde Plena: "
            "Dinheiro, cartão de débito, cartão de crédito (Visa, Mastercard, Elo e American Express). "
            "Parcelamento em até 6 vezes sem juros no cartão de crédito para valores acima de R$ 200. "
            "PIX disponível (chave CNPJ: 12.345.678/0001-90). "
            "Pacientes conveniados devem apresentar a carteirinha na chegada para faturamento direto ao plano."
        ),
    },
    {
        "id": "doc_012",
        "categoria": "localizacao",
        "texto": (
            "Localização e estacionamento da Clínica Saúde Plena: "
            "Endereço: Rua das Flores, 1234 – Jardim Primavera, São Paulo/SP – CEP 01234-567. "
            "Próximo à estação de metrô Consolação (Linha 2 – Verde). "
            "Estacionamento próprio com capacidade para 50 veículos, gratuito para pacientes por até 2 horas. "
            "Para pacientes com mobilidade reduzida, há vagas preferenciais na entrada principal."
        ),
    },
    {
        "id": "doc_013",
        "categoria": "telemedicina",
        "texto": (
            "Serviço de telemedicina da Clínica Saúde Plena: "
            "Consultas online disponíveis para Clínica Geral, Endocrinologia, Psiquiatria e Psicologia. "
            "Atendimento via plataforma própria, acessível pelo site ou aplicativo da clínica. "
            "Horários de telemedicina: segunda a sexta das 08h às 18h. "
            "Cobertos pelos convênios Unimed, Bradesco Saúde e SulAmérica. Particulares: R$ 150 por consulta."
        ),
    },
    {
        "id": "doc_014",
        "categoria": "pediatria",
        "texto": (
            "Atendimento pediátrico na Clínica Saúde Plena: "
            "Consultas de puericultura (acompanhamento do crescimento e desenvolvimento) mensais até 1 ano. "
            "Aplicação de vacinas do calendário infantil conforme SBP (Sociedade Brasileira de Pediatria). "
            "Atendimento de urgência pediátrica durante o horário de funcionamento da clínica. "
            "Sala de espera infantil separada e ambiente adaptado para crianças."
        ),
    },
    {
        "id": "doc_015",
        "categoria": "regras_gerais",
        "texto": (
            "Regras gerais da Clínica Saúde Plena: "
            "É proibido fumar nas dependências da clínica. "
            "Animais de estimação não são permitidos, exceto cães-guia devidamente identificados. "
            "Acompanhantes: cada paciente pode ter no máximo 1 acompanhante nas consultas. "
            "O uso de celular nas áreas de exame deve ser evitado para preservar a privacidade dos pacientes. "
            "A clínica segue rigorosamente a LGPD (Lei Geral de Proteção de Dados) para todos os prontuários."
        ),
    },
]
