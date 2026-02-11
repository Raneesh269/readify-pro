from django.urls import path
from products import views


app_name="products"

urlpatterns=[
    path("add_product",views.addProduct,name="add_product"),
    path("list_products",views.allProducts,name="list_products"),
    path("products_category/<slug:cat_slug>",views.allProducts,name="products_by_category"),

    path("product_detail/<slug:prod_slug>",views.productDetail,name="product_detail"),
    path("edit_product/<slug:prod_slug>",views.editProduct,name="edit_product"),
    path("remove_product/<slug:prod_slug>",views.productDelete,name="delete_product"),
    path("add_product_image",views.addProductImage,name="add_product_image"),

] 