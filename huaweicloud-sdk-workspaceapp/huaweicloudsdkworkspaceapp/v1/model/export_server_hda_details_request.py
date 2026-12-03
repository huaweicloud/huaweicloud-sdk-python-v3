# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ExportServerHdaDetailsRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'server_id': 'str',
        'server_group_id': 'str',
        'server_name': 'str',
        'agent_version': 'str',
        'os_type': 'str',
        'language': 'str'
    }

    attribute_map = {
        'server_id': 'server_id',
        'server_group_id': 'server_group_id',
        'server_name': 'server_name',
        'agent_version': 'agent_version',
        'os_type': 'os_type',
        'language': 'language'
    }

    def __init__(self, server_id=None, server_group_id=None, server_name=None, agent_version=None, os_type=None, language=None):
        r"""ExportServerHdaDetailsRequest

        The model defined in huaweicloud sdk

        :param server_id: 服务器id。
        :type server_id: str
        :param server_group_id: 服务器组id。
        :type server_group_id: str
        :param server_name: 服务器名称。
        :type server_name: str
        :param agent_version: HDA版本号。
        :type agent_version: str
        :param os_type: 操作系统类型： * &#x60;Windows&#x60; - Windows操作系统 * &#x60;Linux&#x60; - Linux操作系统
        :type os_type: str
        :param language: 导出语言： * &#x60;zh-cn&#x60; - 中文 * &#x60;en-us&#x60; - 英文
        :type language: str
        """
        
        

        self._server_id = None
        self._server_group_id = None
        self._server_name = None
        self._agent_version = None
        self._os_type = None
        self._language = None
        self.discriminator = None

        if server_id is not None:
            self.server_id = server_id
        if server_group_id is not None:
            self.server_group_id = server_group_id
        if server_name is not None:
            self.server_name = server_name
        if agent_version is not None:
            self.agent_version = agent_version
        if os_type is not None:
            self.os_type = os_type
        if language is not None:
            self.language = language

    @property
    def server_id(self):
        r"""Gets the server_id of this ExportServerHdaDetailsRequest.

        服务器id。

        :return: The server_id of this ExportServerHdaDetailsRequest.
        :rtype: str
        """
        return self._server_id

    @server_id.setter
    def server_id(self, server_id):
        r"""Sets the server_id of this ExportServerHdaDetailsRequest.

        服务器id。

        :param server_id: The server_id of this ExportServerHdaDetailsRequest.
        :type server_id: str
        """
        self._server_id = server_id

    @property
    def server_group_id(self):
        r"""Gets the server_group_id of this ExportServerHdaDetailsRequest.

        服务器组id。

        :return: The server_group_id of this ExportServerHdaDetailsRequest.
        :rtype: str
        """
        return self._server_group_id

    @server_group_id.setter
    def server_group_id(self, server_group_id):
        r"""Sets the server_group_id of this ExportServerHdaDetailsRequest.

        服务器组id。

        :param server_group_id: The server_group_id of this ExportServerHdaDetailsRequest.
        :type server_group_id: str
        """
        self._server_group_id = server_group_id

    @property
    def server_name(self):
        r"""Gets the server_name of this ExportServerHdaDetailsRequest.

        服务器名称。

        :return: The server_name of this ExportServerHdaDetailsRequest.
        :rtype: str
        """
        return self._server_name

    @server_name.setter
    def server_name(self, server_name):
        r"""Sets the server_name of this ExportServerHdaDetailsRequest.

        服务器名称。

        :param server_name: The server_name of this ExportServerHdaDetailsRequest.
        :type server_name: str
        """
        self._server_name = server_name

    @property
    def agent_version(self):
        r"""Gets the agent_version of this ExportServerHdaDetailsRequest.

        HDA版本号。

        :return: The agent_version of this ExportServerHdaDetailsRequest.
        :rtype: str
        """
        return self._agent_version

    @agent_version.setter
    def agent_version(self, agent_version):
        r"""Sets the agent_version of this ExportServerHdaDetailsRequest.

        HDA版本号。

        :param agent_version: The agent_version of this ExportServerHdaDetailsRequest.
        :type agent_version: str
        """
        self._agent_version = agent_version

    @property
    def os_type(self):
        r"""Gets the os_type of this ExportServerHdaDetailsRequest.

        操作系统类型： * `Windows` - Windows操作系统 * `Linux` - Linux操作系统

        :return: The os_type of this ExportServerHdaDetailsRequest.
        :rtype: str
        """
        return self._os_type

    @os_type.setter
    def os_type(self, os_type):
        r"""Sets the os_type of this ExportServerHdaDetailsRequest.

        操作系统类型： * `Windows` - Windows操作系统 * `Linux` - Linux操作系统

        :param os_type: The os_type of this ExportServerHdaDetailsRequest.
        :type os_type: str
        """
        self._os_type = os_type

    @property
    def language(self):
        r"""Gets the language of this ExportServerHdaDetailsRequest.

        导出语言： * `zh-cn` - 中文 * `en-us` - 英文

        :return: The language of this ExportServerHdaDetailsRequest.
        :rtype: str
        """
        return self._language

    @language.setter
    def language(self, language):
        r"""Sets the language of this ExportServerHdaDetailsRequest.

        导出语言： * `zh-cn` - 中文 * `en-us` - 英文

        :param language: The language of this ExportServerHdaDetailsRequest.
        :type language: str
        """
        self._language = language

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
        if not isinstance(other, ExportServerHdaDetailsRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
