from javaobj import JavaClass, JavaObject

from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.client.ApiClient import ApiClient

# Public authorization contract, callable independently of AccountManager.
IAuthorizationSource.ping
ApiClient.ping

# The javaobj marshaller reads these attributes in its dependency code.
JavaClass.name
JavaClass.serialVersionUID
JavaClass.flags
JavaClass.fields_names
JavaClass.fields_types
JavaClass.superclass
JavaObject.classdesc
