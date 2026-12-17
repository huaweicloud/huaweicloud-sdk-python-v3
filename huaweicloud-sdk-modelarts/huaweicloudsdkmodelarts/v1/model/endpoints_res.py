# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class EndpointsRes:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'dev_service': 'str',
        'key_pair_names': 'list[str]',
        'service': 'str',
        'uri': 'str',
        'version': 'str',
        'extensions': 'dict(str, str)',
        'allowed_access_ips': 'list[str]'
    }

    attribute_map = {
        'dev_service': 'dev_service',
        'key_pair_names': 'key_pair_names',
        'service': 'service',
        'uri': 'uri',
        'version': 'version',
        'extensions': 'extensions',
        'allowed_access_ips': 'allowed_access_ips'
    }

    def __init__(self, dev_service=None, key_pair_names=None, service=None, uri=None, version=None, extensions=None, allowed_access_ips=None):
        r"""EndpointsRes

        The model defined in huaweicloud sdk

        :param dev_service: **参数解释**：访问Notebook的途径。 **取值范围**：枚举类型，取值如下： - NOTEBOOK：可以通过https协议访问Notebook。 - SSH：可以通过SSH协议远程连接Notebook。
        :type dev_service: str
        :param key_pair_names: **参数解释**：SSH密钥对名称列表，允许设置多个密钥对实现同时对SSH实例的访问。 **取值范围**：不涉及。
        :type key_pair_names: list[str]
        :param service: **参数解释**：访问Notebook的途径。 **取值范围**：枚举类型，取值如下： - SSH：可以通过SSH协议远程连接Notebook。 - NOTEBOOK：可以通过Jupyter方式接入Notebook。（创建接口不返回） - CODE_SERVER：可以通过Code-Server方式接入Notebook。（创建接口不返回）
        :type service: str
        :param uri: **参数解释**：实例私有IP地址。 **取值范围**：不涉及。
        :type uri: str
        :param version: **参数解释**：返回Jupyter或Code-Server使用的版本号 **取值范围**：不涉及。
        :type version: str
        :param extensions: **参数解释**：通过应用专属URL直接打开应用进入远程开发模式 **取值范围**：不涉及。
        :type extensions: dict(str, str)
        :param allowed_access_ips: **参数解释**：允许通过SSH协议访问Notebook的公网IP地址白名单列表，默认都可以访问。当配置指定IP后，则仅允许IP所在的客户端实现对Notebook的访问。 **取值范围**：不涉及。
        :type allowed_access_ips: list[str]
        """
        
        

        self._dev_service = None
        self._key_pair_names = None
        self._service = None
        self._uri = None
        self._version = None
        self._extensions = None
        self._allowed_access_ips = None
        self.discriminator = None

        if dev_service is not None:
            self.dev_service = dev_service
        if key_pair_names is not None:
            self.key_pair_names = key_pair_names
        if service is not None:
            self.service = service
        if uri is not None:
            self.uri = uri
        if version is not None:
            self.version = version
        if extensions is not None:
            self.extensions = extensions
        if allowed_access_ips is not None:
            self.allowed_access_ips = allowed_access_ips

    @property
    def dev_service(self):
        r"""Gets the dev_service of this EndpointsRes.

        **参数解释**：访问Notebook的途径。 **取值范围**：枚举类型，取值如下： - NOTEBOOK：可以通过https协议访问Notebook。 - SSH：可以通过SSH协议远程连接Notebook。

        :return: The dev_service of this EndpointsRes.
        :rtype: str
        """
        return self._dev_service

    @dev_service.setter
    def dev_service(self, dev_service):
        r"""Sets the dev_service of this EndpointsRes.

        **参数解释**：访问Notebook的途径。 **取值范围**：枚举类型，取值如下： - NOTEBOOK：可以通过https协议访问Notebook。 - SSH：可以通过SSH协议远程连接Notebook。

        :param dev_service: The dev_service of this EndpointsRes.
        :type dev_service: str
        """
        self._dev_service = dev_service

    @property
    def key_pair_names(self):
        r"""Gets the key_pair_names of this EndpointsRes.

        **参数解释**：SSH密钥对名称列表，允许设置多个密钥对实现同时对SSH实例的访问。 **取值范围**：不涉及。

        :return: The key_pair_names of this EndpointsRes.
        :rtype: list[str]
        """
        return self._key_pair_names

    @key_pair_names.setter
    def key_pair_names(self, key_pair_names):
        r"""Sets the key_pair_names of this EndpointsRes.

        **参数解释**：SSH密钥对名称列表，允许设置多个密钥对实现同时对SSH实例的访问。 **取值范围**：不涉及。

        :param key_pair_names: The key_pair_names of this EndpointsRes.
        :type key_pair_names: list[str]
        """
        self._key_pair_names = key_pair_names

    @property
    def service(self):
        r"""Gets the service of this EndpointsRes.

        **参数解释**：访问Notebook的途径。 **取值范围**：枚举类型，取值如下： - SSH：可以通过SSH协议远程连接Notebook。 - NOTEBOOK：可以通过Jupyter方式接入Notebook。（创建接口不返回） - CODE_SERVER：可以通过Code-Server方式接入Notebook。（创建接口不返回）

        :return: The service of this EndpointsRes.
        :rtype: str
        """
        return self._service

    @service.setter
    def service(self, service):
        r"""Sets the service of this EndpointsRes.

        **参数解释**：访问Notebook的途径。 **取值范围**：枚举类型，取值如下： - SSH：可以通过SSH协议远程连接Notebook。 - NOTEBOOK：可以通过Jupyter方式接入Notebook。（创建接口不返回） - CODE_SERVER：可以通过Code-Server方式接入Notebook。（创建接口不返回）

        :param service: The service of this EndpointsRes.
        :type service: str
        """
        self._service = service

    @property
    def uri(self):
        r"""Gets the uri of this EndpointsRes.

        **参数解释**：实例私有IP地址。 **取值范围**：不涉及。

        :return: The uri of this EndpointsRes.
        :rtype: str
        """
        return self._uri

    @uri.setter
    def uri(self, uri):
        r"""Sets the uri of this EndpointsRes.

        **参数解释**：实例私有IP地址。 **取值范围**：不涉及。

        :param uri: The uri of this EndpointsRes.
        :type uri: str
        """
        self._uri = uri

    @property
    def version(self):
        r"""Gets the version of this EndpointsRes.

        **参数解释**：返回Jupyter或Code-Server使用的版本号 **取值范围**：不涉及。

        :return: The version of this EndpointsRes.
        :rtype: str
        """
        return self._version

    @version.setter
    def version(self, version):
        r"""Sets the version of this EndpointsRes.

        **参数解释**：返回Jupyter或Code-Server使用的版本号 **取值范围**：不涉及。

        :param version: The version of this EndpointsRes.
        :type version: str
        """
        self._version = version

    @property
    def extensions(self):
        r"""Gets the extensions of this EndpointsRes.

        **参数解释**：通过应用专属URL直接打开应用进入远程开发模式 **取值范围**：不涉及。

        :return: The extensions of this EndpointsRes.
        :rtype: dict(str, str)
        """
        return self._extensions

    @extensions.setter
    def extensions(self, extensions):
        r"""Sets the extensions of this EndpointsRes.

        **参数解释**：通过应用专属URL直接打开应用进入远程开发模式 **取值范围**：不涉及。

        :param extensions: The extensions of this EndpointsRes.
        :type extensions: dict(str, str)
        """
        self._extensions = extensions

    @property
    def allowed_access_ips(self):
        r"""Gets the allowed_access_ips of this EndpointsRes.

        **参数解释**：允许通过SSH协议访问Notebook的公网IP地址白名单列表，默认都可以访问。当配置指定IP后，则仅允许IP所在的客户端实现对Notebook的访问。 **取值范围**：不涉及。

        :return: The allowed_access_ips of this EndpointsRes.
        :rtype: list[str]
        """
        return self._allowed_access_ips

    @allowed_access_ips.setter
    def allowed_access_ips(self, allowed_access_ips):
        r"""Sets the allowed_access_ips of this EndpointsRes.

        **参数解释**：允许通过SSH协议访问Notebook的公网IP地址白名单列表，默认都可以访问。当配置指定IP后，则仅允许IP所在的客户端实现对Notebook的访问。 **取值范围**：不涉及。

        :param allowed_access_ips: The allowed_access_ips of this EndpointsRes.
        :type allowed_access_ips: list[str]
        """
        self._allowed_access_ips = allowed_access_ips

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, EndpointsRes):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
