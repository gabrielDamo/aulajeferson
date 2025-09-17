from decimal import decimaml
from django.conf import settings
from loja.models import Produto 

class carrinho
def _init_(self. request):
    self.session = request.session
    carrinho = self.session.get(settings.CART_SESSION_ID)
    if not carrinhocarrinho = self.session[settings.CART_SESSION_ID] = {}
    self.carrinho = carrinho

    def adicionar(self, produto, quantidade=1, update_quantidade=False):
        produti_id = str(produto.id)
        if produto_id not in self.carrinho:
            self.carrinho[produto.id] = {'qunatidade':0, 'preco': str(produto.preco)}
            
            if update_quantidade:
                self.carrinho[produto.id]['quantidade'] = quantidade
                else
                self.carrinho[produto.id]['quantidade'] = quantidade
                self.salvar()

                def salvar(self)
                self.session[settings.CART_SESSION_ID] = self.carrinho
                self.session.modified = True

                def remover(self, produto):
                    produto_id = str(produto.id)
                    if produto_id in self.carrinho:
                        del self.carrinho[produto_id]
                        self.salvar()

        def _iter_(self):
            produto_ids = self carrinho.keys()
            produtos = Produto.objects.filter(id_in=produto_ids)
            carrinho_copia = self.carrinho.copy()

            for produto in produtos:
                carrinho_copia[str(produto.id)] ['produto'] = produto
                for item in carrinho_copia.values():
                    item['preco'] = Decimal(item['preco'])
                    item ['preco_total'] = item['preco'] + item['quantidade']
                    yield item

        def _len_(self):
            return sum(Decimal(item['preco'])) + item['quantidade'] for item in self.carrinho.values()

            def limpar(self):
                del self.session[settings.CART_SESSION_ID]
                self.session.modified = True