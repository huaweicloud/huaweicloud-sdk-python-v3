# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class HdaVersionStatistic:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'agent_version': 'str',
        'os_type': 'str',
        'server_count': 'int'
    }

    attribute_map = {
        'agent_version': 'agent_version',
        'os_type': 'os_type',
        'server_count': 'server_count'
    }

    def __init__(self, agent_version=None, os_type=None, server_count=None):
        r"""HdaVersionStatistic

        The model defined in huaweicloud sdk

        :param agent_version: HDA版本号。
        :type agent_version: str
        :param os_type: 操作系统类型： * &#x60;Windows&#x60; - Windows操作系统 * &#x60;Linux&#x60; - Linux操作系统
        :type os_type: str
        :param server_count: 该版本下的云应用服务器数量。
        :type server_count: int
        """
        
        

        self._agent_version = None
        self._os_type = None
        self._server_count = None
        self.discriminator = None

        if agent_version is not None:
            self.agent_version = agent_version
        if os_type is not None:
            self.os_type = os_type
        if server_count is not None:
            self.server_count = server_count

    @property
    def agent_version(self):
        r"""Gets the agent_version of this HdaVersionStatistic.

        HDA版本号。

        :return: The agent_version of this HdaVersionStatistic.
        :rtype: str
        """
        return self._agent_version

    @agent_version.setter
    def agent_version(self, agent_version):
        r"""Sets the agent_version of this HdaVersionStatistic.

        HDA版本号。

        :param agent_version: The agent_version of this HdaVersionStatistic.
        :type agent_version: str
        """
        self._agent_version = agent_version

    @property
    def os_type(self):
        r"""Gets the os_type of this HdaVersionStatistic.

        操作系统类型： * `Windows` - Windows操作系统 * `Linux` - Linux操作系统

        :return: The os_type of this HdaVersionStatistic.
        :rtype: str
        """
        return self._os_type

    @os_type.setter
    def os_type(self, os_type):
        r"""Sets the os_type of this HdaVersionStatistic.

        操作系统类型： * `Windows` - Windows操作系统 * `Linux` - Linux操作系统

        :param os_type: The os_type of this HdaVersionStatistic.
        :type os_type: str
        """
        self._os_type = os_type

    @property
    def server_count(self):
        r"""Gets the server_count of this HdaVersionStatistic.

        该版本下的云应用服务器数量。

        :return: The server_count of this HdaVersionStatistic.
        :rtype: int
        """
        return self._server_count

    @server_count.setter
    def server_count(self, server_count):
        r"""Sets the server_count of this HdaVersionStatistic.

        该版本下的云应用服务器数量。

        :param server_count: The server_count of this HdaVersionStatistic.
        :type server_count: int
        """
        self._server_count = server_count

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
        if not isinstance(other, HdaVersionStatistic):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
