from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Preformatted

# Crear documento PDF
pdf_filename = "flutter_lints_rules.pdf"
doc = SimpleDocTemplate(pdf_filename, pagesize=letter)
styles = getSampleStyleSheet()

# Estilos
title_style = styles["Heading1"]
subtitle_style = styles["Heading2"]
normal_style = styles["Normal"]
code_style = ParagraphStyle("Code", fontName="Courier", fontSize=9, leading=11)

# --- Función para añadir metadatos ---
def add_metadata(canvas, doc):
    canvas.setAuthor("Pierre Juarez")
    canvas.setTitle("Guía de Reglas Linter Flutter/Dart")
    canvas.setSubject("Colección de reglas de lint traducidas al español con ejemplos prácticos.")
    canvas.setKeywords("flutter, dart, linter, reglas, desarrollo, buenas prácticas")

# Contenido inicial
story = []
story.append(Paragraph("Guía de Reglas de Linter en Flutter/Dart", title_style))
story.append(Spacer(1, 12))
story.append(Paragraph("Este documento explica cada regla del linter de Dart/Flutter con ejemplos de código en español.", normal_style))
story.append(Spacer(1, 20))


# Lista de reglas con explicaciones y ejemplos
rules = [
    ("always_declare_return_types",
     "Siempre declara el tipo de retorno de las funciones en lugar de dejar que Dart lo infiera.",
     "// Mal\nfoo() => \"hola\";\n\n// Bien\nString foo() => \"hola\";"),

    ("always_put_control_body_on_new_line",
     "Fuerza a que el cuerpo de un if/for/while empiece en la siguiente línea.",
     "// Mal\nif (x) print(\"hola\");\n\n// Bien\nif (x)\n  print(\"hola\");"),

    ("always_put_required_named_parameters_first",
     "Los parámetros nombrados obligatorios deben ir antes que los opcionales.",
     "// Mal\nvoid crearUsuario({String? nickname, required String nombre});\n\n// Bien\nvoid crearUsuario({required String nombre, String? nickname});"),

    ("always_specify_types",
     "Siempre especifica tipos en lugar de usar 'var'.",
     "// Mal\nvar lista = <String>[];\n\n// Bien\nList<String> lista = [];"),

    ("always_use_package_imports",
     "Obliga a usar imports con package: en lugar de relativos.",
     "// Mal\nimport '../utils/helpers.dart';\n\n// Bien\nimport 'package:mi_app/utils/helpers.dart';"),

    ("annotate_overrides",
     "Siempre usa @override al sobrescribir métodos de una superclase.",
     "class A {\n  void hola() {}\n}\n\nclass B extends A {\n  // Mal\n  void hola() {}\n\n  // Bien\n  @override\n  void hola() {}\n}"),

    ("annotate_redeclares",
     "Usa @redeclare cuando reutilizas miembros de un mixin (Dart 3.2+).",
     "// Ejemplo\nmixin M {\n  void foo() {}\n}\n\nclass A with M {\n  @redeclare\n  void foo() {}\n}"),

    ("avoid_annotating_with_dynamic",
     "No uses 'dynamic' explícitamente en anotaciones.",
     "// Mal\nvoid foo(dynamic x) {}\n\n// Bien\nvoid foo(x) {}"),

    ("avoid_bool_literals_in_conditional_expressions",
     "Evita expresiones como cond ? true : false.",
     "// Mal\nbool activo = edad > 18 ? true : false;\n\n// Bien\nbool activo = edad > 18;"),

    ("avoid_catches_without_on_clauses",
     "No uses catch genérico sin especificar tipo de excepción.",
     "// Mal\ntry {} catch (e) {}\n\n// Bien\ntry {} on FormatException catch (e) {}"),

    ("avoid_catching_errors",
     "No atrapes errores del sistema (Error), solo excepciones (Exception).",
     "// Mal\ncatch (Error e) {}\n\n// Bien\ncatch (Exception e) {}"),

    ("avoid_classes_with_only_static_members",
     "Evita clases que solo contienen métodos estáticos.",
     "// Mal\nclass Utils {\n  static void printHola() {}\n}\n\n// Bien\nvoid printHola() {}"),

    ("avoid_double_and_int_checks",
     "No uses chequeos redundantes como 'x is int || x is double'. Mejor usa num.",
     "// Mal\nif (x is int || x is double) {}\n\n// Bien\nif (x is num) {}"),

    ("avoid_dynamic_calls",
     "Evita llamar métodos en variables dynamic.",
     "dynamic x = \"hola\";\n// Mal\nx.noExiste();"),

    ("avoid_empty_else",
     "No uses bloques else vacíos.",
     "// Mal\nif (x) { print(\"ok\"); } else {}\n\n// Bien\nif (x) {\n  print(\"ok\");\n}"),

    ("avoid_equals_and_hash_code_on_mutable_classes",
     "No sobreescribas == y hashCode en clases que tienen campos mutables.",
     "// Mal\nclass Persona {\n  String nombre;\n  Persona(this.nombre);\n\n  @override\n  bool operator ==(Object other) => other is Persona && other.nombre == nombre;\n}\n\n// Bien\nclass Persona {\n  final String nombre;\n  const Persona(this.nombre);\n\n  @override\n  bool operator ==(Object other) => other is Persona && other.nombre == nombre;\n}"),

    ("avoid_escaping_inner_quotes",
     "Evita usar demasiados escapes en strings, usa comillas alternas mejor.",
     "// Mal\nString s = \"Ella dijo: \\\"hola\\\"\";\n\n// Bien\nString s = 'Ella dijo: \"hola\"';"),

    ("avoid_field_initializers_in_const_classes",
     "No inicialices campos directamente en clases const con valores no const.",
     "// Mal\nclass A {\n  final DateTime x = DateTime.now();\n  const A();\n}\n\n// Bien\nclass A {\n  final int x;\n  const A(this.x);\n}"),

    ("avoid_final_parameters",
     "Evita marcar parámetros como final, mejor usa final en variables internas.",
     "// Mal\nvoid saludar(final String nombre) {}\n\n// Bien\nvoid saludar(String nombre) {\n  final copia = nombre;\n}"),

    ("avoid_function_literals_in_foreach_calls",
     "Evita funciones anónimas en forEach, mejor usa un for normal.",
     "// Mal\nlista.forEach((e) => print(e));\n\n// Bien\nfor (var e in lista) {\n  print(e);\n}"),

    ("avoid_futureor_void",
     "Evita usar FutureOr<void>, puede causar confusión.",
     "// Mal\nFutureOr<void> cargar() {}\n\n// Bien\nFuture<void> cargar() async {}"),

    ("avoid_implementing_value_types",
     "No implementes clases como int, double, String, bool.",
     "// Mal\nclass MiInt implements int {}\n\n// Bien\nclass MiEntero {}"),

    ("avoid_init_to_null",
     "No inicialices variables a null explícitamente.",
     "// Mal\nString? nombre = null;\n\n// Bien\nString? nombre;"),

    ("avoid_js_rounded_ints",
     "Evita usar operaciones que dependan del redondeo raro de JS al compilar a web.",
     "// Ejemplo\n// Mal en JS: (0.1 + 0.2).toInt() puede dar resultados inesperados"),

    ("avoid_multiple_declarations_per_line",
     "No declares múltiples variables en la misma línea.",
     "// Mal\nint a = 1, b = 2;\n\n// Bien\nint a = 1;\nint b = 2;"),

    ("avoid_null_checks_in_equality_operators",
     "No verifiques null en el operador ==, usa 'other is Tipo'.",
     "// Mal\nbool operator ==(Object? other) => other != null && other is Persona;\n\n// Bien\nbool operator ==(Object other) => other is Persona;"),

    ("avoid_positional_boolean_parameters",
     "Evita parámetros booleanos posicionales, usa parámetros nombrados.",
     "// Mal\nvoid crearUsuario(String nombre, bool activo);\n\n// Bien\nvoid crearUsuario(String nombre, {required bool activo});"),

    ("avoid_print",
     "Evita usar print en producción, usa un logger.",
     "// Mal\nprint(\"Error\");\n\n// Bien\nlogger.log(\"Error\");"),

    ("avoid_private_typedef_functions",
     "Evita typedef privados para funciones, usa funciones anónimas o públicas.",
     "// Mal\ntypedef _Fn = void Function();\n\n// Bien\ntypedef Fn = void Function();"),

    ("avoid_redundant_argument_values",
     "No pases argumentos que son iguales al valor por defecto.",
     "// Mal\nText(\"Hola\", softWrap: true);\n\n// Bien\nText(\"Hola\");"),

    ("avoid_relative_lib_imports",
     "Evita imports relativos dentro de lib/, usa package:.",
     "// Mal\nimport '../utils/helpers.dart';\n\n// Bien\nimport 'package:mi_app/utils/helpers.dart';"),

    ("avoid_renaming_method_parameters",
     "Evita renombrar parámetros heredados en overrides.",
     "// Mal\nclass A {\n  void foo(int a) {}\n}\n\nclass B extends A {\n  @override\n  void foo(int b) {}\n}\n\n// Bien\nclass B extends A {\n  @override\n  void foo(int a) {}\n}"),

    ("avoid_return_types_on_setters",
     "No declares tipo de retorno en un setter (siempre es void).",
     "// Mal\nset valor(int v) => _v = v;\n\n// Bien\nset valor(int v) {\n  _v = v;\n}"),

    ("avoid_returning_null_for_void",
     "No devuelvas null en funciones void.",
     "// Mal\nvoid foo() { return null; }\n\n// Bien\nvoid foo() {}"),

    ("avoid_returning_this",
     "Evita retornar this en métodos, rompe el encapsulamiento.",
     "// Mal\nclass A {\n  A reset() { return this; }\n}\n\n// Bien\nclass A {\n  void reset() {}\n}"),

    ("avoid_setters_without_getters",
     "No declares setters sin su respectivo getter.",
     "// Mal\nset nombre(String v) {}\n\n// Bien\nString get nombre => _nombre;\nset nombre(String v) => _nombre = v;"),

    ("avoid_shadowing_type_parameters",
     "No uses nombres de genéricos iguales a otros ya declarados.",
     "// Mal\nclass A<T> {\n  void foo<T>() {}\n}\n\n// Bien\nclass A<T> {\n  void foo<U>() {}\n}"),

    ("avoid_single_cascade_in_expression_statements",
     "Evita usar un solo .. (cascade) como statement, mejor asigna directo.",
     "// Mal\nobj..toString();\n\n// Bien\nobj.toString();"),

    ("avoid_slow_async_io",
     "Evita operaciones IO lentas sin aislar en isolate.",
     "// Mal\nawait File('data.txt').readAsString();\n\n// Bien\nawait compute(leerArchivo, 'data.txt');"),

    ("avoid_type_to_string",
     "Evita usar runtimeType.toString(), no es confiable en web.",
     "// Mal\nprint(obj.runtimeType.toString());\n\n// Bien\nprint(obj.runtimeType);"),
    
    ("avoid_types_as_parameter_names",
     "No uses nombres de tipos (String, int, etc.) como nombres de parámetros.",
     "// Mal\nvoid foo(int String) {}\n\n// Bien\nvoid foo(int length) {}"),

    ("avoid_types_on_closure_parameters",
     "Evita especificar tipos en closures si se pueden inferir.",
     "// Mal\nlist.forEach((String item) => print(item));\n\n// Bien\nlist.forEach((item) => print(item));"),

    ("avoid_unnecessary_containers",
     "No uses un Container vacío si puedes usar un widget más simple.",
     "// Mal\nContainer(child: Text('Hola'));\n\n// Bien\nPadding(padding: EdgeInsets.all(8), child: Text('Hola'));"),

    ("avoid_unused_constructor_parameters",
     "No declares parámetros en un constructor si no los usas.",
     "// Mal\nclass Persona {\n  String nombre;\n  Persona(this.nombre, int edad);\n}\n\n// Bien\nclass Persona {\n  String nombre;\n  Persona(this.nombre);\n}"),

    ("avoid_void_async",
     "No marques métodos async como void, usa Future<void>.",
     "// Mal\nvoid cargar() async {}\n\n// Bien\nFuture<void> cargar() async {}"),

    ("avoid_web_libraries_in_flutter",
     "Evita importar librerías de dart:web_* en Flutter.",
     "// Mal\nimport 'dart:html';\n\n// Bien\nimport 'package:flutter/widgets.dart';"),

    ("await_only_futures",
     "Solo usa await con objetos Future.",
     "// Mal\nawait 42;\n\n// Bien\nawait Future.value(42);"),

    ("camel_case_extensions",
     "Los nombres de extensiones deben estar en camelCase.",
     "// Mal\nextension MY_EXTENSION on String {}\n\n// Bien\nextension MyExtension on String {}"),

    ("camel_case_types",
     "Los nombres de clases, enums y typedefs deben estar en PascalCase.",
     "// Mal\nclass persona {}\n\n// Bien\nclass Persona {}"),

    ("cancel_subscriptions",
     "Cancela siempre los StreamSubscriptions para evitar fugas de memoria.",
     "// Mal\nsub = stream.listen((_) {});\n\n// Bien\nsub = stream.listen((_) {});\n...\nsub.cancel();"),

    ("cascade_invocations",
     "Prefiere usar cascades (..).",
     "// Mal\nfinal buffer = StringBuffer();\nbuffer.write('a');\nbuffer.write('b');\n\n// Bien\nfinal buffer = StringBuffer()\n  ..write('a')\n  ..write('b');"),

    ("cast_nullable_to_non_nullable",
     "No conviertas un valor nullable a non-nullable usando as sin control.",
     "// Mal\nString s = (x as String);\n\n// Bien\nif (x is String) {\n  String s = x;\n}"),

    ("close_sinks",
     "Cierra siempre los StreamController y sinks.",
     "// Mal\nfinal c = StreamController();\n// nunca se cierra\n\n// Bien\nfinal c = StreamController();\n...\nc.close();"),

    ("collection_methods_unrelated_type",
     "No uses métodos de colección con tipos incorrectos.",
     "// Mal\nList<int> lista = [1, 2];\nlista.contains('hola');\n\n// Bien\nlista.contains(2);"),

    ("combinators_ordering",
     "Ordena show/hide en imports alfabéticamente.",
     "// Mal\nimport 'a.dart' show b, a;\n\n// Bien\nimport 'a.dart' show a, b;"),

    ("comment_references",
     "En comentarios /// usa referencias válidas entre [] a símbolos existentes.",
     "/// Mal: referencia inexistente [Foo]\n/// Bien: referencia a clase real [String]"),

    ("conditional_uri_does_not_exist",
     "Verifica que los imports condicionales apunten a archivos existentes.",
     "// Mal\nimport 'foo_none.dart' if (dart.library.io) 'foo_io.dart';\n// foo_none.dart no existe"),

    ("constant_identifier_names",
     "Las constantes deben estar en mayúsculas con guiones bajos.",
     "// Mal\nconst piValue = 3.14;\n\n// Bien\nconst PI_VALUE = 3.14;"),

    ("control_flow_in_finally",
     "No uses return/break/continue/throw dentro de finally.",
     "// Mal\ntry {} finally { return; }\n\n// Bien\ntry {} finally { limpiar(); }"),

    ("curly_braces_in_flow_control_structures",
     "Siempre usa llaves en if/else/for/while, incluso si es una línea.",
     "// Mal\nif (x) print('ok');\n\n// Bien\nif (x) { print('ok'); }"),

    ("dangling_library_doc_comments",
     "No dejes comentarios de documentación /// sin aplicarlos a nada.",
     "/// Comentario\n// Mal: sin clase o función debajo"),

    ("depend_on_referenced_packages",
     "Si importas un paquete, debe estar en pubspec.yaml.",
     "// Mal\nimport 'package:http/http.dart'; // pero no está en pubspec\n\n// Bien\n# pubspec.yaml incluye http"),

    ("deprecated_consistency",
     "Si usas @Deprecated, sigue el formato estándar con mensaje.",
     "// Mal\n@Deprecated('Usar nuevaFuncion')\n\n// Bien\n@Deprecated('Usar nuevaFuncion en su lugar')"),

    ("deprecated_member_use_from_same_package",
     "Si un miembro está deprecado en tu mismo paquete, no lo uses.",
     "// Mal\nusarFuncionVieja();\n\n// Bien\nusarFuncionNueva();"),

    ("diagnostic_describe_all_properties",
     "En widgets con Diagnosticable, describe todas las propiedades en debugFillProperties.",
     "// Mal\n@override\nvoid debugFillProperties(DiagnosticPropertiesBuilder properties) {\n  super.debugFillProperties(properties);\n}\n\n// Bien\n@override\nvoid debugFillProperties(DiagnosticPropertiesBuilder properties) {\n  super.debugFillProperties(properties);\n  properties.add(StringProperty('title', title));\n}"),

    ("directives_ordering",
     "Ordena imports: primero Dart, luego packages, luego locales.",
     "// Mal\nimport 'package:mi_app/x.dart';\nimport 'dart:math';\n\n// Bien\nimport 'dart:math';\nimport 'package:mi_app/x.dart';"),

    ("discarded_futures",
     "No ignores un Future sin await.",
     "// Mal\ncargar(); // se descarta\n\n// Bien\nawait cargar();"),

    ("do_not_use_environment",
     "No uses const bool.fromEnvironment o similares directamente.",
     "// Mal\nif (const bool.fromEnvironment('dart.vm.product')) {}\n\n// Bien\nusar kReleaseMode de Flutter"),

    ("document_ignores",
     "Cada // ignore debe tener comentario explicando por qué.",
     "// Mal\n// ignore: unused_local_variable\n\n// Bien\n// ignore: unused_local_variable -- necesario para test"),

    ("empty_catches",
     "No dejes bloques catch vacíos.",
     "// Mal\ntry { foo(); } catch (e) {}\n\n// Bien\ntry { foo(); } catch (e) { print(e); }"),

    ("empty_constructor_bodies",
     "Prefiere usar ; en constructores vacíos.",
     "// Mal\nclass A { A() {} }\n\n// Bien\nclass A { A(); }"),

    ("empty_statements",
     "Evita usar ; como statement vacío.",
     "// Mal\nif (x); {}\n\n// Bien\nif (x) {}"),

    ("eol_at_end_of_file",
     "Todos los archivos deben terminar con salto de línea.",
     "// Mal: sin salto de línea\nclass A {}\n\n// Bien:\nclass A {}\n"),

    ("exhaustive_cases",
     "Los switch sobre enums deben cubrir todos los casos.",
     "// Mal\nswitch(color) { case Color.red: break; }\n\n// Bien\nswitch(color) {\n case Color.red: break;\n case Color.blue: break;\n}"),

    ("file_names",
     "Los archivos deben estar en snake_case.",
     "// Mal\nUserProfile.dart\n\n// Bien\nuser_profile.dart"),

    ("flutter_style_todos",
     "Los TODO deben estar en formato TODO(nombre): mensaje.",
     "// Mal\n// TODO arreglar\n\n// Bien\n// TODO(pierre): arreglar bug de login"),

    ("hash_and_equals",
     "Si sobreescribes == debes sobreescribir hashCode.",
     "// Mal\nclass A {\n  @override\n  bool operator ==(Object other) => true;\n}\n\n// Bien\nclass A {\n  @override\n  bool operator ==(Object other) => true;\n  @override\n  int get hashCode => 0;\n}"),

    ("implementation_imports",
     "No importes archivos de src/ directamente desde otros paquetes.",
     "// Mal\nimport 'package:mi_paquete/src/utils.dart';\n\n// Bien\nimport 'package:mi_paquete/utils.dart';"),

    ("implicit_call_tearoffs",
     "Puedes usar tear-offs de call directamente.",
     "// Mal\nvar fn = obj.call;\n\n// Bien\nvar fn = obj;"),

    ("implicit_reopen",
     "Evita reabrir librerías implícitamente con part/part of incorrectos.",
     "// Mal\npart of 'a.dart'; // sin librería padre\n\n// Bien\nlibrary mi_lib;\npart 'a.dart';"),

    ("invalid_case_patterns",
     "Evita patrones inválidos en switch-case (Dart >=3).",
     "// Mal\nswitch (x) {\n  case String y: break; // inválido\n}\n\n// Bien\nswitch (x) {\n  case var y when y is String: break;\n}"),

    ("invalid_runtime_check_with_js_interop_types",
     "Evita usar 'is' o 'as' con tipos que provienen de JS interop.",
     "// Mal\nif (x is JSObject) {}\n\n// Bien\nusa las APIs provistas para JS interop"),
    
     ("join_return_with_assignment",
     "Une la asignación con el return en una sola instrucción.",
     "// Mal\nint foo() {\n  var x = 5;\n  return x;\n}\n\n// Bien\nint foo() {\n  return 5;\n}"),

    ("leading_newlines_in_multiline_strings",
     "Evita saltos de línea iniciales innecesarios en strings multilínea.",
     "// Mal\nvar s = '''\nHola\nMundo''';\n\n// Bien\nvar s = '''Hola\nMundo''';"),

    ("library_annotations",
     "Requiere que las anotaciones de librería estén antes de cualquier declaración.",
     "// Mal\nlibrary mi_lib;\n@deprecated\n\n// Bien\n@deprecated\nlibrary mi_lib;"),

    ("library_names",
     "Los nombres de librerías deben estar en minúsculas y con guiones bajos.",
     "// Mal\nlibrary MiLib;\n\n// Bien\nlibrary mi_lib;"),

    ("library_prefixes",
     "Los prefijos de librerías deben usar lowerCamelCase.",
     "// Mal\nimport 'dart:math' as MATH;\n\n// Bien\nimport 'dart:math' as math;"),

    ("library_private_types_in_public_api",
     "No expongas tipos privados (con _) en APIs públicas.",
     "// Mal\nclass _Interna {}\n\npublic void usar(_Interna x) {}\n\n// Bien\nclass Publica {}"),

    ("lines_longer_than_80_chars",
     "Evita líneas con más de 80 caracteres para mejorar legibilidad.",
     "// Mal\nfinal mensaje = 'Este es un texto muy largo que sobrepasa los 80 caracteres en una sola línea.';\n\n// Bien\nfinal mensaje = 'Este es un texto muy largo que '\n    'se divide en varias líneas.';"),

    ("literal_only_boolean_expressions",
     "No uses literales booleanos directos como condición.",
     "// Mal\nif (true) {}\n\n// Bien\nwhile (list.isNotEmpty) {}"),

    ("matching_super_parameters",
     "Los nombres de parámetros en super deben coincidir con los de la clase padre.",
     "// Mal\nclass A { A({required int edad}); }\nclass B extends A { B({required int years}) : super(edad: years); }\n\n// Bien\nclass B extends A { B({required int edad}) : super(edad: edad); }"),

    ("missing_code_block_language_in_doc_comment",
     "Incluye el lenguaje en los bloques de código en comentarios de documentación.",
     "/// ```\n/// var x = 1;\n/// ```\n\n// Bien\n/// ```dart\n/// var x = 1;\n/// ```"),

    ("missing_whitespace_between_adjacent_strings",
     "Agrega un espacio entre strings adyacentes si forman una oración.",
     "// Mal\nprint('Hola''Mundo');\n\n// Bien\nprint('Hola ' 'Mundo');"),

    ("no_adjacent_strings_in_list",
     "Evita concatenar strings adyacentes dentro de listas.",
     "// Mal\nvar lista = ['Hola' 'Mundo'];\n\n// Bien\nvar lista = ['Hola Mundo'];"),

    ("no_default_cases",
     "Evita default en switch si ya se manejan todos los casos.",
     "// Mal\nswitch(x) {\n  case 1: break;\n  default: break;\n}\n\n// Bien\nswitch(x) {\n  case 1: break;\n}"),

    ("no_duplicate_case_values",
     "No uses valores repetidos en un switch.",
     "// Mal\nswitch(x) {\n  case 1: break;\n  case 1: break;\n}\n\n// Bien\nswitch(x) {\n  case 1: break;\n  case 2: break;\n}"),

    ("no_leading_underscores_for_library_prefixes",
     "No uses prefijos de librería con _. ",
     "// Mal\nimport 'dart:math' as _math;\n\n// Bien\nimport 'dart:math' as math;"),

    ("no_leading_underscores_for_local_identifiers",
     "Evita identificadores locales con _. ",
     "// Mal\nvar _contador = 0;\n\n// Bien\nvar contador = 0;"),

    ("no_literal_bool_comparisons",
     "No compares con true/false directamente.",
     "// Mal\nif (x == true) {}\n\n// Bien\nif (x) {}"),

    ("no_logic_in_create_state",
     "No pongas lógica en createState() de StatefulWidget.",
     "// Mal\nclass MiWidget extends StatefulWidget {\n  @override\n  State createState() {\n    print('Creando');\n    return _MiState();\n  }\n}\n\n// Bien\nclass MiWidget extends StatefulWidget {\n  @override\n  State createState() => _MiState();\n}"),

    ("no_runtimeType_toString",
     "No uses runtimeType.toString() porque depende de minificación.",
     "// Mal\nprint(obj.runtimeType.toString());\n\n// Bien\nprint(obj is MiClase);"),

    ("no_self_assignments",
     "No te asignes una variable a sí misma.",
     "// Mal\nx = x;\n\n// Bien\nx = nuevoValor;"),

    ("no_wildcard_variable_uses",
     "No uses '_' como variable fuera de patrones.",
     "// Mal\nvar _ = obtenerValor();\n\n// Bien\nvar valor = obtenerValor();"),

    ("non_constant_identifier_names",
     "Usa lowerCamelCase para variables, UpperCamelCase para clases.",
     "// Mal\nvar MI_VARIABLE = 1;\n\n// Bien\nvar miVariable = 1;"),

    ("noop_primitive_operations",
     "Evita operaciones primitivas que no hacen nada.",
     "// Mal\nx + 0;\ny * 1;\n\n// Bien\nx + 2;"),

    ("null_check_on_nullable_type_parameter",
     "Evita usar '!' en parámetros de tipo anulables.",
     "// Mal\nT! foo<T>(T? x) => x!;\n\n// Bien\nT foo<T extends Object>(T x) => x;"),

    ("null_closures",
     "No uses funciones anónimas que devuelvan null explícitamente.",
     "// Mal\nlist.forEach((e) { return null; });\n\n// Bien\nlist.forEach((e) {});"),

    ("omit_local_variable_types",
     "Prefiere var si el tipo es obvio.",
     "// Mal\nString nombre = 'Pierre';\n\n// Bien\nvar nombre = 'Pierre';"),

    ("omit_obvious_local_variable_types",
     "No declares tipo redundante si ya es inferible.",
     "// Mal\nint x = 0;\n\n// Bien\nvar x = 0;"),

    ("omit_obvious_property_types",
     "No declares tipo explícito en propiedades si es redundante.",
     "// Mal\nclass A { int x = 0; }\n\n// Bien\nclass A { var x = 0; }"),

    ("one_member_abstracts",
     "Evita clases abstractas con un solo miembro.",
     "// Mal\nabstract class A { void foo(); }\n\n// Bien\ntypedef Foo = void Function();"),

    ("only_throw_errors",
     "Solo lanza objetos que extiendan Exception o Error.",
     "// Mal\nthrow 'error';\n\n// Bien\nthrow Exception('error');"),

    ("overridden_fields",
     "No sobrescribas campos con el mismo nombre en subclases.",
     "// Mal\nclass A { int x = 0; }\nclass B extends A { int x = 1; }\n\n// Bien\nclass B extends A { int y = 1; }"),

    ("package_names",
     "Los nombres de paquetes deben estar en minúsculas con guiones bajos.",
     "// Mal\npackage:MiApp\n\n// Bien\npackage:mi_app"),

    ("package_prefixed_library_names",
     "Las librerías deben empezar con el nombre del paquete.",
     "// Mal\nlibrary utils;\n\n// Bien\nlibrary mi_app.utils;"),

    ("parameter_assignments",
     "No reasignes directamente parámetros de funciones.",
     "// Mal\nvoid foo(int x) { x = 2; }\n\n// Bien\nvoid foo(int x) { var y = x + 1; }"),

    ("prefer_adjacent_string_concatenation",
     "Prefiere concatenar strings adyacentes en lugar de usar '+'.",
     "// Mal\nvar s = 'Hola' + ' Mundo';\n\n// Bien\nvar s = 'Hola' ' Mundo';"),

    ("prefer_asserts_in_initializer_lists",
     "Usa asserts en la lista de inicializadores en constructores.",
     "// Mal\nMiClase(int x) { assert(x > 0); }\n\n// Bien\nMiClase(int x) : assert(x > 0);"),

    ("prefer_asserts_with_message",
     "Incluye mensajes en los asserts.",
     "// Mal\nassert(x > 0);\n\n// Bien\nassert(x > 0, 'x debe ser positivo');"),

    ("prefer_collection_literals",
     "Usa literales [] {} en lugar de constructores explícitos.",
     "// Mal\nvar lista = List<int>();\n\n// Bien\nvar lista = <int>[];"),

    ("prefer_conditional_assignment",
     "Prefiere asignación condicional en lugar de if.",
     "// Mal\nif (x == null) x = 1;\n\n// Bien\nx ??= 1;"),

    ("prefer_const_constructors",
     "Usa const en constructores cuando sea posible.",
     "// Mal\nvar p = Punto(0,0);\n\n// Bien\nvar p = const Punto(0,0);"),

    ("prefer_const_constructors_in_immutables",
     "Usa const en constructores de clases inmutables.",
     "// Mal\nclass A extends StatelessWidget { A(); }\n\n// Bien\nclass A extends StatelessWidget { const A(); }"),

    ("prefer_const_declarations",
     "Usa const en variables cuando su valor sea inmutable en tiempo de compilación.",
     "// Mal\nfinal x = 3.14;\n\n// Bien\nconst x = 3.14;"),

    ("prefer_const_literals_to_create_immutables",
     "Prefiere literales const para colecciones inmutables.",
     "// Mal\nfinal lista = [1,2,3];\n\n// Bien\nconst lista = [1,2,3];"),

    ("prefer_constructors_over_static_methods",
     "Usa constructores en vez de métodos estáticos de fábrica cuando sea posible.",
     "// Mal\nclass A { static A crear() => A(); }\n\n// Bien\nclass A { A(); }"),

    ("prefer_contains",
     "Usa contains() en vez de indexOf() >= 0.",
     "// Mal\nif (lista.indexOf(x) >= 0) {}\n\n// Bien\nif (lista.contains(x)) {}"),

    ("prefer_double_quotes",
     "Prefiere comillas dobles para strings.",
     "// Mal\nvar s = 'hola';\n\n// Bien\nvar s = \"hola\";"),

    ("prefer_expression_function_bodies",
     "Usa => para funciones de una sola expresión.",
     "// Mal\nint foo() { return 1; }\n\n// Bien\nint foo() => 1;"),

    ("prefer_final_fields",
     "Prefiere final en campos que no cambian.",
     "// Mal\nint x;\n\n// Bien\nfinal int x;"),

    ("prefer_final_in_for_each",
     "Usa final en variables de forEach si no cambian.",
     "// Mal\nlist.forEach((e) { print(e); });\n\n// Bien\nlist.forEach((final e) { print(e); });"),

    ("prefer_final_locals",
     "Prefiere final en variables locales que no se reasignan.",
     "// Mal\nvar x = 5;\nx = 6;\n\n// Bien\nfinal x = 5;"),

    ("prefer_final_parameters",
     "Prefiere final en parámetros de función.",
     "// Mal\nvoid foo(int x) {}\n\n// Bien\nvoid foo(final int x) {}"),

    ("prefer_for_elements_to_map_fromIterable",
     "Usa for en literales de colección en lugar de map().",
     "// Mal\nvar lista = List.generate(3, (i) => i * 2);\n\n// Bien\nvar lista = [for (var i in [0,1,2]) i*2];"),

    ("prefer_foreach",
     "Prefiere forEach sobre for para iterar cuando no necesitas el índice.",
     "// Mal\nfor (var i = 0; i < lista.length; i++) print(lista[i]);\n\n// Bien\nlista.forEach(print);"),

    ("prefer_function_declarations_over_variables",
     "Prefiere declarar funciones en lugar de asignarlas a variables.",
     "// Mal\nvar f = () => 1;\n\n// Bien\nint f() => 1;"),

    ("prefer_generic_function_type_aliases",
     "Usa typedef genéricos en lugar de Function().",
     "// Mal\ntypedef Comparador = int Function(String a, String b);\n\n// Bien\ntypedef Comparador<T> = int Function(T a, T b);"),

    ("prefer_if_elements_to_conditional_expressions",
     "Usa if dentro de colecciones en lugar de operador ternario.",
     "// Mal\nvar lista = [cond ? 1 : 2];\n\n// Bien\nvar lista = [if (cond) 1 else 2];"),
    
        ("prefer_if_null_operators",
     "Prefiere usar ?? en lugar de if para valores nulos.",
     "// Mal\nvar x = a != null ? a : b;\n\n// Bien\nvar x = a ?? b;"),

    ("prefer_initializing_formals",
     "Prefiere inicializar campos directamente desde parámetros del constructor.",
     "// Mal\nclass A {\n  final int x;\n  A(int x) : this.x = x;\n}\n\n// Bien\nclass A {\n  final int x;\n  A(this.x);\n}"),

    ("prefer_inlined_adds",
     "Prefiere usar literales con ... en lugar de add().",
     "// Mal\nvar lista = [];\nlista.add(1);\n\n// Bien\nvar lista = [1];"),

    ("prefer_int_literals",
     "Prefiere enteros literales en lugar de doubles cuando es posible.",
     "// Mal\ndouble x = 2.0;\n\n// Bien\ndouble x = 2;"),

    ("prefer_interpolation_to_compose_strings",
     "Prefiere interpolación de strings en lugar de concatenación.",
     "// Mal\nvar s = 'Hola ' + nombre;\n\n// Bien\nvar s = 'Hola $nombre';"),

    ("prefer_is_empty",
     "Usa .isEmpty en lugar de length == 0.",
     "// Mal\nif (lista.length == 0) {}\n\n// Bien\nif (lista.isEmpty) {}"),

    ("prefer_is_not_empty",
     "Usa .isNotEmpty en lugar de length > 0.",
     "// Mal\nif (lista.length > 0) {}\n\n// Bien\nif (lista.isNotEmpty) {}"),

    ("prefer_is_not_operator",
     "Prefiere usar !is en lugar de !(x is ...).",
     "// Mal\nif (!(x is String)) {}\n\n// Bien\nif (x is! String) {}"),

    ("prefer_iterable_whereType",
     "Prefiere whereType<T>() para filtrar listas.",
     "// Mal\nvar strings = lista.where((e) => e is String).cast<String>();\n\n// Bien\nvar strings = lista.whereType<String>();"),

    ("prefer_mixin",
     "Prefiere mixin en lugar de clases abstractas sin constructores.",
     "// Mal\nabstract class M {}\n\n// Bien\nmixin M {}"),

    ("prefer_null_aware_method_calls",
     "Usa ?. para invocar métodos en objetos anulables.",
     "// Mal\nif (x != null) x.foo();\n\n// Bien\nx?.foo();"),

    ("prefer_null_aware_operators",
     "Usa ??, ??= y ?. en lugar de if anidados para null.",
     "// Mal\nif (a == null) a = b;\n\n// Bien\na ??= b;"),

    ("prefer_relative_imports",
     "Prefiere imports relativos dentro del mismo paquete.",
     "// Mal\nimport 'package:mi_app/src/a.dart';\n\n// Bien\nimport 'a.dart';"),

    ("prefer_single_quotes",
     "Prefiere comillas simples en strings.",
     "// Mal\nvar s = \"hola\";\n\n// Bien\nvar s = 'hola';"),

    ("prefer_spread_collections",
     "Prefiere usar ... en colecciones en lugar de addAll.",
     "// Mal\nvar lista = []..addAll(otraLista);\n\n// Bien\nvar lista = [...otraLista];"),

    ("prefer_typing_uninitialized_variables",
     "Declara el tipo de variables sin inicializar.",
     "// Mal\nvar x;\n\n// Bien\nint x;"),

    ("prefer_void_to_null",
     "Prefiere usar void en lugar de Null en retornos.",
     "// Mal\nNull foo() {}\n\n// Bien\nvoid foo() {}"),

    ("provide_deprecation_message",
     "Agrega un mensaje explicativo al marcar algo como @deprecated.",
     "// Mal\n@deprecated\nvoid foo() {}\n\n// Bien\n@Deprecated('Usa bar() en su lugar')\nvoid foo() {}"),

    ("public_member_api_docs",
     "Documenta los miembros públicos con ///.",
     "// Mal\nclass A { void foo() {} }\n\n// Bien\nclass A {\n  /// Llama una acción\n  void foo() {}\n}"),

    ("recursive_getters",
     "Evita getters que se llaman a sí mismos.",
     "// Mal\nint get x => x;\n\n// Bien\nint get x => _x;"),

    ("require_trailing_commas",
     "Usa comas finales en listas y parámetros multilínea.",
     "// Mal\nvar lista = [\n  1,\n  2\n];\n\n// Bien\nvar lista = [\n  1,\n  2,\n];"),

    ("secure_pubspec_urls",
     "Usa siempre HTTPS en pubspec.yaml.",
     "// Mal\nhomepage: http://ejemplo.com\n\n// Bien\nhomepage: https://ejemplo.com"),

    ("sized_box_for_whitespace",
     "Usa SizedBox en lugar de Container para espacios vacíos.",
     "// Mal\nContainer(width: 10);\n\n// Bien\nSizedBox(width: 10);"),

    ("sized_box_shrink_expand",
     "Usa SizedBox.shrink o SizedBox.expand en lugar de Container vacío.",
     "// Mal\nContainer();\n\n// Bien\nSizedBox.shrink();"),

    ("slash_for_doc_comments",
     "Usa /// en lugar de /** */ para doc comments.",
     "/// Comentario de documentación"),

    ("sort_child_properties_last",
     "child debe ir al final en constructores de widgets.",
     "// Mal\nContainer(child: Text('hola'), width: 10);\n\n// Bien\nContainer(width: 10, child: Text('hola'));"),

    ("sort_constructors_first",
     "Declara constructores antes de otros miembros.",
     "// Mal\nclass A { void foo() {} A(); }\n\n// Bien\nclass A { A(); void foo() {} }"),

    ("sort_pub_dependencies",
     "Ordena las dependencias en pubspec.yaml alfabéticamente.",
     "// Mal\nhttp: ^1.0.0\ncupertino_icons: ^1.0.0\n\n// Bien\ncupertino_icons: ^1.0.0\nhttp: ^1.0.0"),

    ("sort_unnamed_constructors_first",
     "Los constructores sin nombre deben ir primero.",
     "// Mal\nclass A { A.named(); A(); }\n\n// Bien\nclass A { A(); A.named(); }"),

    ("specify_nonobvious_local_variable_types",
     "Declara el tipo explícito si no es obvio.",
     "// Mal\nvar x = obtenerAlgo();\n\n// Bien\nMiClase x = obtenerAlgo();"),

    ("specify_nonobvious_property_types",
     "Declara el tipo explícito en propiedades si no es evidente.",
     "// Mal\nclass A { var x = obtenerAlgo(); }\n\n// Bien\nclass A { MiClase x = obtenerAlgo(); }"),

    ("strict_top_level_inference",
     "Restringe la inferencia en variables globales para mayor claridad.",
     "// Mal\nvar x = obtenerAlgo();\n\n// Bien\nMiClase x = obtenerAlgo();"),

    ("switch_on_type",
     "Permite usar switch con tipos (desde Dart 3).",
     "// Bien\nswitch (obj) {\n  case String s: print(s);\n  case int i: print(i);\n}"),

    ("test_types_in_equals",
     "Compara tipos en == antes de comparar propiedades.",
     "// Mal\nbool operator ==(o) => o is A && o.x == x;\n\n// Bien\nbool operator ==(Object o) => o is A && o.x == x;"),

    ("throw_in_finally",
     "No uses throw en finally.",
     "// Mal\ntry {} finally { throw Error(); }\n\n// Bien\ntry { throw Error(); } finally {}"),

    ("tighten_type_of_initializing_formals",
     "Usa el tipo más específico posible en inicializadores de parámetros.",
     "// Mal\nclass A { Object x; A(this.x); }\n\n// Bien\nclass A { String x; A(this.x); }"),

    ("type_annotate_public_apis",
     "Declara tipos explícitos en APIs públicas.",
     "// Mal\nfoo() => 1;\n\n// Bien\nint foo() => 1;"),

    ("type_init_formals",
     "No declares tipo redundante en inicializadores de parámetros.",
     "// Mal\nclass A { int x; A(int this.x); }\n\n// Bien\nclass A { int x; A(this.x); }"),

    ("type_literal_in_constant_pattern",
     "No uses Type literal en patrones const.",
     "// Mal\nif (x case const int) {}\n\n// Bien\nif (x case int) {}"),

    ("unawaited_futures",
     "Marca futuros no esperados con unawaited().",
     "// Mal\nf();\n\n// Bien\nunawaited(f());"),

    ("unintended_html_in_doc_comment",
     "Evita HTML accidental en comentarios de documentación.",
     "// Mal\n/// <div>\n\n// Bien\n/// Usa Markdown en su lugar"),

    ("unnecessary_async",
     "No marques funciones como async si no usan await.",
     "// Mal\nFuture foo() async => 1;\n\n// Bien\nFuture foo() => Future.value(1);"),

    ("unnecessary_await_in_return",
     "Evita usar await en returns directos.",
     "// Mal\nreturn await foo();\n\n// Bien\nreturn foo();"),

    ("unnecessary_brace_in_string_interps",
     "No uses llaves innecesarias en interpolaciones.",
     "// Mal\n'Hola ${nombre}';\n\n// Bien\n'Hola $nombre';"),

    ("unnecessary_breaks",
     "No uses break innecesarios en switch.",
     "// Mal\ncase 1: foo(); break; break;\n\n// Bien\ncase 1: foo(); break;"),

    ("unnecessary_const",
     "No uses const redundante.",
     "// Mal\nconst x = const [];\n\n// Bien\nconst x = [];"),

    ("unnecessary_constructor_name",
     "No uses el nombre de clase en redirecciones redundantes.",
     "// Mal\nclass A { A.A(); }\n\n// Bien\nclass A { A(); }"),

    ("unnecessary_final",
     "Evita usar final innecesario en variables que no lo requieren.",
     "// Mal\nfinal x = 1;\n\n// Bien\nconst x = 1;"),

    ("unnecessary_getters_setters",
     "No declares getters/setters innecesarios.",
     "// Mal\nint get x => _x;\n\n// Bien\nusa directamente _x;"),

    ("unnecessary_ignore",
     "No uses // ignore si no es necesario.",
     "// Mal\n// ignore: unused_local_variable\nvar x = 1;\n\n// Bien\nvar x = 1;"),

    ("unnecessary_lambdas",
     "No uses lambdas innecesarias.",
     "// Mal\nlist.forEach((e) => print(e));\n\n// Bien\nlist.forEach(print);"),

    ("unnecessary_late",
     "Evita late innecesario en variables.",
     "// Mal\nlate int x = 0;\n\n// Bien\nint x = 0;"),

    ("unnecessary_library_directive",
     "No declares library innecesario en archivos únicos.",
     "// Mal\nlibrary mi_lib;\n\n// Bien\n// sin library"),

    ("unnecessary_library_name",
     "No declares nombres de librerías innecesarios.",
     "// Mal\nlibrary mi_app;\n\n// Bien\n// omitido"),

    ("unnecessary_new",
     "No uses new en Dart moderno.",
     "// Mal\nvar x = new A();\n\n// Bien\nvar x = A();"),

    ("unnecessary_null_aware_assignments",
     "Evita ??= innecesario.",
     "// Mal\nx ??= x;\n\n// Bien\nx = x;"),

    ("unnecessary_null_aware_operator_on_extension_on_nullable",
     "Evita usar ?. en extensiones donde no aplica.",
     "// Mal\nx?.ext;\n\n// Bien\nx.ext;"),

    ("unnecessary_null_checks",
     "No uses '!' innecesarios.",
     "// Mal\nx!.foo();\n\n// Bien\nx.foo();"),

    ("unnecessary_null_in_if_null_operators",
     "No uses null redundante en ??.",
     "// Mal\nx ?? null;\n\n// Bien\nx;"),

    ("unnecessary_nullable_for_final_variable_declarations",
     "No declares final variables como anulables si no lo son.",
     "// Mal\nfinal int? x = 1;\n\n// Bien\nfinal int x = 1;"),

    ("unnecessary_overrides",
     "No sobrescribas métodos sin cambios.",
     "// Mal\n@override\nvoid foo() => super.foo();\n\n// Bien\nusa el método heredado directamente"),

    ("unnecessary_parenthesis",
     "No uses paréntesis innecesarios.",
     "// Mal\nif ((x > 0)) {}\n\n// Bien\nif (x > 0) {}"),

    ("unnecessary_raw_strings",
     "Evita r'' innecesarios.",
     "// Mal\nr'Hola';\n\n// Bien\n'Hola';"),

    ("unnecessary_statements",
     "Evita expresiones solas que no hacen nada.",
     "// Mal\nx + 1;\n\n// Bien\nprint(x + 1);"),

    ("unnecessary_string_escapes",
     "No uses escapes innecesarios.",
     "// Mal\nvar s = 'Hola\\nMundo';\n\n// Bien\nvar s = 'Hola\nMundo';"),

    ("unnecessary_string_interpolations",
     "Evita interpolaciones innecesarias.",
     "// Mal\n'${'hola'}';\n\n// Bien\n'hola';"),

    ("unnecessary_this",
     "Evita this innecesario.",
     "// Mal\nthis.x = 1;\n\n// Bien\nx = 1;"),

    ("unnecessary_to_list_in_spreads",
     "Evita convertir en lista solo para spread.",
     "// Mal\n[...otraLista.toList()]\n\n// Bien\n[...otraLista]"),

    ("unnecessary_unawaited",
     "Evita futuros sin await ni unawaited().",
     "// Mal\nf();\n\n// Bien\nunawaited(f());"),

    ("unnecessary_underscores",
     "Evita guiones bajos innecesarios en nombres.",
     "// Mal\nvar _miVariable;\n\n// Bien\nvar miVariable;"),

    ("unreachable_from_main",
     "El código debe ser accesible desde main().",
     "// Mal\nvoid helper() {}\n\n// Bien\nvoid main() { helper(); }"),

    ("unrelated_type_equality_checks",
     "Evita comparaciones == entre tipos no relacionados.",
     "// Mal\nif ('hola' == 1) {}\n\n// Bien\nif ('hola' == 'mundo') {}"),

    ("unsafe_variance",
     "Evita variancia insegura en genéricos.",
     "// Mal\nclass A<T> {}\nA<Object> a = A<String>();\n\n// Bien\nusa tipos compatibles"),

    ("use_build_context_synchronously",
     "Evita usar BuildContext después de await.",
     "// Mal\nawait Future.delayed(Duration(seconds: 1));\nNavigator.of(context).push(...);\n\n// Bien\nif (!mounted) return;\nNavigator.of(context).push(...);"),

    ("use_colored_box",
     "Usa ColoredBox en lugar de Container solo con color.",
     "// Mal\nContainer(color: Colors.red);\n\n// Bien\nColoredBox(color: Colors.red);"),

    ("use_decorated_box",
     "Usa DecoratedBox en lugar de Container solo con decoración.",
     "// Mal\nContainer(decoration: BoxDecoration(color: Colors.red));\n\n// Bien\nDecoratedBox(decoration: BoxDecoration(color: Colors.red));"),

    ("use_enums",
     "Prefiere enums sobre constantes enteras.",
     "// Mal\nconst int rojo = 0;\n\n// Bien\nenum Color { rojo, verde, azul }"),

    ("use_full_hex_values_for_flutter_colors",
     "Usa 8 dígitos en colores hex (incluyendo alfa).",
     "// Mal\nColor(0xFF0000);\n\n// Bien\nColor(0xFFFF0000);"),

    ("use_function_type_syntax_for_parameters",
     "Usa la sintaxis moderna para parámetros función.",
     "// Mal\nvoid foo(Function(String) f);\n\n// Bien\nvoid foo(void Function(String) f);"),

    ("use_if_null_to_convert_nulls_to_bools",
     "Usa ?? para convertir null en bool.",
     "// Mal\nvar b = a == null ? false : a;\n\n// Bien\nvar b = a ?? false;"),

    ("use_is_even_rather_than_modulo",
     "Usa isEven/isOdd en lugar de % 2.",
     "// Mal\nif (x % 2 == 0) {}\n\n// Bien\nif (x.isEven) {}"),

    ("use_key_in_widget_constructors",
     "Incluye siempre Key en constructores de widgets.",
     "// Mal\nclass A extends StatelessWidget { const A(); }\n\n// Bien\nclass A extends StatelessWidget { const A({super.key}); }"),

    ("use_late_for_private_fields_and_variables",
     "Usa late para inicializar campos privados no inmediatos.",
     "// Mal\nString? _nombre;\n\n// Bien\nlate String _nombre;"),

    ("use_named_constants",
     "Usa constantes con nombre en lugar de valores mágicos.",
     "// Mal\nEdgeInsets.all(8);\n\n// Bien\nEdgeInsets.zero;"),

    ("use_null_aware_elements",
     "Usa elementos null-aware en colecciones.",
     "// Mal\nvar lista = cond ? [1] : [];\n\n// Bien\nvar lista = [if (cond) 1];"),

    ("use_raw_strings",
     "Usa raw strings para regex y rutas.",
     "// Mal\nvar r = \"\\\\d+\";\n\n// Bien\nvar r = r'\\d+';"),

    ("use_rethrow_when_possible",
     "Usa rethrow para preservar stacktrace.",
     "// Mal\ncatch (e) { throw e; }\n\n// Bien\ncatch (e) { rethrow; }"),
    
       ("use_setters_to_change_properties",
     "Usa setters en lugar de métodos para cambiar propiedades.",
     "// Mal\nclass Persona {\n  String nombre = '';\n  void setNombre(String nuevo) => nombre = nuevo;\n}\n\n// Bien\nclass Persona {\n  String nombre = '';\n  set nombrePersona(String nuevo) => nombre = nuevo;\n}"),

    ("use_string_buffers",
     "Para concatenar muchas cadenas usa StringBuffer en lugar de '+'.",
     "// Mal\nvar s = '';\nfor (var i in [1,2,3]) {\n  s += i.toString();\n}\n\n// Bien\nvar buffer = StringBuffer();\nfor (var i in [1,2,3]) {\n  buffer.write(i);\n}\nvar s = buffer.toString();"),

    ("use_string_in_part_of_directives",
     "El `part of` debe usar un string literal, no un identificador.",
     "// Mal\npart of my_lib;\n\n// Bien\npart of 'my_lib.dart';"),

    ("use_super_parameters",
     "Usa super parámetros en constructores para inicializar directamente las propiedades de la superclase.",
     "// Mal\nclass B extends A {\n  B(String name) : super(name);\n}\n\n// Bien\nclass B extends A {\n  B(super.name);\n}"),

    ("use_test_throws_matchers",
     "En tests, usa `throwsA` en lugar de try/catch manual.",
     "// Mal\ntry {\n  foo();\n  fail('debe lanzar');\n} catch (e) {}\n\n// Bien\nexpect(() => foo(), throwsA(isA<Exception>()));"),

    ("use_to_and_as_if_applicable",
     "Usa `as` o `.toX` cuando conviertas tipos, evita conversiones manuales.",
     "// Mal\nString s = num.toString();\n\n// Bien\nString s = num as String;"),

    ("use_truncating_division",
     "Para división entera usa `~/` en lugar de convertir manualmente.",
     "// Mal\nint x = (5 / 2).toInt();\n\n// Bien\nint x = 5 ~/ 2;"),

    ("valid_regexps",
     "Los patrones RegExp deben ser válidos.",
     "// Mal\nRegExp(r'[');\n\n// Bien\nRegExp(r'[a-z]');"),

    ("void_checks",
     "No uses valores de retorno de funciones void en expresiones.",
     "// Mal\nvar x = print('hola');\n\n// Bien\nprint('hola');")
    
]

# Agregar reglas al PDF
for name, explanation, code in rules:
    story.append(Paragraph(name, subtitle_style))
    story.append(Paragraph(explanation, normal_style))
    story.append(Preformatted(code, code_style))
    story.append(Spacer(1, 12))

# Construir el PDF con metadatos en la primera página
doc.build(story, onFirstPage=add_metadata)
pdf_filename
