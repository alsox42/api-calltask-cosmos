-- Inserir SLAs
INSERT INTO core_sla (id, nome, descricao, tempo_resposta, tempo_solucao) VALUES
(1, 'SLA Básico', 'SLA para tickets de baixa prioridade', '24:00:00', '72:00:00'),
(2, 'SLA Médio', 'SLA para tickets de média prioridade', '12:00:00', '48:00:00'),
(3, 'SLA Crítico', 'SLA para tickets de alta prioridade', '04:00:00', '24:00:00');

-- Inserir Categorias
INSERT INTO core_categoria (id, nome, descricao, sla_id) VALUES
(1, 'Suporte Técnico', 'Problemas técnicos e suporte', 1),
(2, 'Financeiro', 'Questões financeiras e pagamentos', 2),
(3, 'Urgente', 'Problemas críticos que precisam de atenção imediata', 3);

-- Inserir Usuários (exceto admin que já existe)
INSERT INTO core_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined, nome, tipo, ativo, criado_em, atualizado_em) VALUES
('22222222-2222-2222-2222-222222222222', 'pbkdf2_sha256$600000$hash123$hash123', NULL, false, 'atendente1', 'Atendente', 'Um', 'atendente1@example.com', false, true, NOW(), 'Atendente Um', 'analista', true, NOW(), NOW()),
('33333333-3333-3333-3333-333333333333', 'pbkdf2_sha256$600000$hash123$hash123', NULL, false, 'atendente2', 'Atendente', 'Dois', 'atendente2@example.com', false, true, NOW(), 'Atendente Dois', 'analista', true, NOW(), NOW()),
('44444444-4444-4444-4444-444444444444', 'pbkdf2_sha256$600000$hash123$hash123', NULL, false, 'cliente1', 'Cliente', 'Um', 'cliente1@example.com', false, true, NOW(), 'Cliente Um', 'usuario', true, NOW(), NOW()),
('55555555-5555-5555-5555-555555555555', 'pbkdf2_sha256$600000$hash123$hash123', NULL, false, 'cliente2', 'Cliente', 'Dois', 'cliente2@example.com', false, true, NOW(), 'Cliente Dois', 'usuario', true, NOW(), NOW());

-- Inserir Tickets
INSERT INTO core_ticket (id, titulo, descricao, prioridade, status, categoria_id, criado_por_id, atribuido_para_id, prazo_resposta, prazo_solucao, resolvido_em, criado_em, atualizado_em) VALUES
('aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa', 'Problema com login', 'Não consigo acessar minha conta', 'media', 'aberto', 1, '44444444-4444-4444-4444-444444444444', '22222222-2222-2222-2222-222222222222', NOW() + INTERVAL '12 hours', NOW() + INTERVAL '48 hours', NULL, NOW(), NOW()),
('bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb', 'Erro no pagamento', 'Pagamento não está sendo processado', 'alta', 'em_andamento', 2, '55555555-5555-5555-5555-555555555555', '33333333-3333-3333-3333-333333333333', NOW() + INTERVAL '4 hours', NOW() + INTERVAL '24 hours', NULL, NOW(), NOW()),
('cccccccc-cccc-cccc-cccc-cccccccccccc', 'Sistema lento', 'O sistema está muito lento', 'baixa', 'resolvido', 1, '44444444-4444-4444-4444-444444444444', '22222222-2222-2222-2222-222222222222', NOW() - INTERVAL '24 hours', NOW() - INTERVAL '12 hours', NOW(), NOW() - INTERVAL '1 day', NOW());

-- Inserir Interações
INSERT INTO core_interacao (id, ticket_id, usuario_id, mensagem, criado_em) VALUES
('dddddddd-dddd-dddd-dddd-dddddddddddd', 'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa', '44444444-4444-4444-4444-444444444444', 'Estou tendo problemas para fazer login no sistema', NOW()),
('eeeeeeee-eeee-eeee-eeee-eeeeeeeeeeee', 'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa', '22222222-2222-2222-2222-222222222222', 'Vou verificar o problema do login', NOW() + INTERVAL '1 hour'),
('ffffffff-ffff-ffff-ffff-ffffffffffff', 'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb', '55555555-5555-5555-5555-555555555555', 'O pagamento não está sendo processado', NOW()),
('gggggggg-gggg-gggg-gggg-gggggggggggg', 'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb', '33333333-3333-3333-3333-333333333333', 'Estou analisando o problema do pagamento', NOW() + INTERVAL '1 hour');

-- Inserir Anexos
INSERT INTO core_anexo (id, ticket_id, nome_arquivo, caminho_arquivo, criado_em) VALUES
('hhhhhhhh-hhhh-hhhh-hhhh-hhhhhhhhhhhh', 'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa', 'erro_login.png', '/uploads/erro_login.png', NOW()),
('iiiiiiii-iiii-iiii-iiii-iiiiiiiiiiii', 'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb', 'comprovante.pdf', '/uploads/comprovante.pdf', NOW());

-- Inserir Notificações
INSERT INTO core_notificacao (id, usuario_id, ticket_id, mensagem, lida, criada_em) VALUES
('jjjjjjjj-jjjj-jjjj-jjjj-jjjjjjjjjjjj', '22222222-2222-2222-2222-222222222222', 'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa', 'Novo ticket atribuído: Problema com login', false, NOW()),
('kkkkkkkk-kkkk-kkkk-kkkk-kkkkkkkkkkkk', '33333333-3333-3333-3333-333333333333', 'bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb', 'Novo ticket atribuído: Erro no pagamento', false, NOW()),
('llllllll-llll-llll-llll-llllllllllll', '44444444-4444-4444-4444-444444444444', 'aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa', 'Seu ticket foi atualizado', false, NOW());

-- Inserir Avaliações
INSERT INTO core_avaliacao (id, ticket_id, usuario_id, nota, comentario, criado_em) VALUES
('mmmmmmmm-mmmm-mmmm-mmmm-mmmmmmmmmmmm', 'cccccccc-cccc-cccc-cccc-cccccccccccc', '44444444-4444-4444-4444-444444444444', 5, 'Excelente atendimento!', NOW());

-- Inserir Artigos
INSERT INTO core_artigo (id, titulo, conteudo, categoria_id, criado_por_id, ativo, criado_em, atualizado_em) VALUES
('nnnnnnnn-nnnn-nnnn-nnnn-nnnnnnnnnnnn', 'Como fazer login', 'Passo a passo para fazer login no sistema...', 1, '11111111-1111-1111-1111-111111111111', true, NOW(), NOW()),
('oooooooo-oooo-oooo-oooo-oooooooooooo', 'Problemas comuns de pagamento', 'Lista de problemas comuns e suas soluções...', 2, '11111111-1111-1111-1111-111111111111', true, NOW(), NOW()); 