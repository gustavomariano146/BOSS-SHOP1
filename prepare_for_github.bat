@echo off
echo ========================================
echo PREPARANDO BOSS SHOPP PARA GITHUB
echo ========================================

echo Limpando arquivos desnecessários...
if exist ".git" rmdir /s /q ".git"
if exist "node_modules" rmdir /s /q "node_modules"
if exist "__pycache__" rmdir /s /q "__pycache__"
if exist "*.pyc" del /q "*.pyc"

echo Criando arquivo ZIP para upload...
powershell -command "Compress-Archive -Path * -DestinationPath boss-shop-ready.zip -Force"

echo ========================================
echo PREPARAÇÃO CONCLUÍDA!
echo ========================================
echo 
echo Arquivos preparados:
echo - boss-shop-ready.zip (para upload no GitHub)
echo - Todos os arquivos de configuração estão prontos
echo 
echo PRÓXIMOS PASSOS:
echo 1. Acesse github.com/gustavomariano146
echo 2. Crie um novo repositório chamado "boss-shop"
echo 3. Faça upload do arquivo boss-shop-ready.zip
echo 4. Ou arraste todos os arquivos desta pasta
echo 
echo PARA DEPLOY NO RENDER:
echo 1. Acesse render.com
echo 2. Conecte sua conta GitHub
echo 3. Selecione o repositório boss-shop
echo 4. O Render detectará automaticamente o render.yaml
echo ========================================

pause