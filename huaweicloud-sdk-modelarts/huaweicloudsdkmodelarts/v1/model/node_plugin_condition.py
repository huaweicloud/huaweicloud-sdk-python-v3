# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class NodePluginCondition:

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
        'version': 'str',
        'phase': 'str',
        'reason': 'str'
    }

    attribute_map = {
        'name': 'name',
        'version': 'version',
        'phase': 'phase',
        'reason': 'reason'
    }

    def __init__(self, name=None, version=None, phase=None, reason=None):
        r"""NodePluginCondition

        The model defined in huaweicloud sdk

        :param name: **参数解释**：节点安装插件名称
        :type name: str
        :param version: **参数解释**：节点安装插件版本
        :type version: str
        :param phase: **参数解释**：节点安装插件当前状态 **取值范围**：可选值如下： Running：运行中 Pending：待安装 Updating：升级中 Abnormal：状态异常 Deleting：删除中
        :type phase: str
        :param reason: **参数解释**：节点安装插件进入当前状态的原因描述
        :type reason: str
        """
        
        

        self._name = None
        self._version = None
        self._phase = None
        self._reason = None
        self.discriminator = None

        if name is not None:
            self.name = name
        if version is not None:
            self.version = version
        if phase is not None:
            self.phase = phase
        if reason is not None:
            self.reason = reason

    @property
    def name(self):
        r"""Gets the name of this NodePluginCondition.

        **参数解释**：节点安装插件名称

        :return: The name of this NodePluginCondition.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this NodePluginCondition.

        **参数解释**：节点安装插件名称

        :param name: The name of this NodePluginCondition.
        :type name: str
        """
        self._name = name

    @property
    def version(self):
        r"""Gets the version of this NodePluginCondition.

        **参数解释**：节点安装插件版本

        :return: The version of this NodePluginCondition.
        :rtype: str
        """
        return self._version

    @version.setter
    def version(self, version):
        r"""Sets the version of this NodePluginCondition.

        **参数解释**：节点安装插件版本

        :param version: The version of this NodePluginCondition.
        :type version: str
        """
        self._version = version

    @property
    def phase(self):
        r"""Gets the phase of this NodePluginCondition.

        **参数解释**：节点安装插件当前状态 **取值范围**：可选值如下： Running：运行中 Pending：待安装 Updating：升级中 Abnormal：状态异常 Deleting：删除中

        :return: The phase of this NodePluginCondition.
        :rtype: str
        """
        return self._phase

    @phase.setter
    def phase(self, phase):
        r"""Sets the phase of this NodePluginCondition.

        **参数解释**：节点安装插件当前状态 **取值范围**：可选值如下： Running：运行中 Pending：待安装 Updating：升级中 Abnormal：状态异常 Deleting：删除中

        :param phase: The phase of this NodePluginCondition.
        :type phase: str
        """
        self._phase = phase

    @property
    def reason(self):
        r"""Gets the reason of this NodePluginCondition.

        **参数解释**：节点安装插件进入当前状态的原因描述

        :return: The reason of this NodePluginCondition.
        :rtype: str
        """
        return self._reason

    @reason.setter
    def reason(self, reason):
        r"""Sets the reason of this NodePluginCondition.

        **参数解释**：节点安装插件进入当前状态的原因描述

        :param reason: The reason of this NodePluginCondition.
        :type reason: str
        """
        self._reason = reason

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
        if not isinstance(other, NodePluginCondition):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
