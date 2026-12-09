function confirmarExclusao(tipo) {
    return confirm('Tem certeza que deseja excluir este ' + tipo + '? Esta ação não pode ser desfeita.');
}

document.addEventListener('DOMContentLoaded', function() {
    const inputData = document.getElementById('data_devolucao_prevista');
    if (inputData) {
        const hoje = new Date().toISOString().split('T')[0];
        inputData.min = hoje;
        const dataSugerida = new Date();
        dataSugerida.setDate(dataSugerida.getDate() + 7);
        inputData.value = dataSugerida.toISOString().split('T')[0];
    }
});