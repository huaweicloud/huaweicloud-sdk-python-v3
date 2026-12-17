# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ExtensionInfo:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'name': 'str',
        'status': 'str',
        'version': 'str'
    }

    attribute_map = {
        'name': 'name',
        'status': 'status',
        'version': 'version'
    }

    def __init__(self, name=None, status=None, version=None):
        r"""ExtensionInfo

        The model defined in huaweicloud sdk

        :param name: **参数解释**: 插件名称，例如：\&quot;telescope\&quot; **取值范围**: 长度为[1,64]个字符 
        :type name: str
        :param status: **参数解释**:  插件状态 **取值范围**: - none: 未安装 - running: 运行中 - stopped: 已停止 - fault: 故障（进程异常） - unknown: 故障（连接异常） 
        :type status: str
        :param version: **参数解释**: 插件版本，例如：2.7.6 **取值范围**: 长度为[1,32]个字符 
        :type version: str
        """
        
        

        self._name = None
        self._status = None
        self._version = None
        self.discriminator = None

        if name is not None:
            self.name = name
        if status is not None:
            self.status = status
        if version is not None:
            self.version = version

    @property
    def name(self):
        r"""Gets the name of this ExtensionInfo.

        **参数解释**: 插件名称，例如：\"telescope\" **取值范围**: 长度为[1,64]个字符 

        :return: The name of this ExtensionInfo.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this ExtensionInfo.

        **参数解释**: 插件名称，例如：\"telescope\" **取值范围**: 长度为[1,64]个字符 

        :param name: The name of this ExtensionInfo.
        :type name: str
        """
        self._name = name

    @property
    def status(self):
        r"""Gets the status of this ExtensionInfo.

        **参数解释**:  插件状态 **取值范围**: - none: 未安装 - running: 运行中 - stopped: 已停止 - fault: 故障（进程异常） - unknown: 故障（连接异常） 

        :return: The status of this ExtensionInfo.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ExtensionInfo.

        **参数解释**:  插件状态 **取值范围**: - none: 未安装 - running: 运行中 - stopped: 已停止 - fault: 故障（进程异常） - unknown: 故障（连接异常） 

        :param status: The status of this ExtensionInfo.
        :type status: str
        """
        self._status = status

    @property
    def version(self):
        r"""Gets the version of this ExtensionInfo.

        **参数解释**: 插件版本，例如：2.7.6 **取值范围**: 长度为[1,32]个字符 

        :return: The version of this ExtensionInfo.
        :rtype: str
        """
        return self._version

    @version.setter
    def version(self, version):
        r"""Sets the version of this ExtensionInfo.

        **参数解释**: 插件版本，例如：2.7.6 **取值范围**: 长度为[1,32]个字符 

        :param version: The version of this ExtensionInfo.
        :type version: str
        """
        self._version = version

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
        if not isinstance(other, ExtensionInfo):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
