# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class RestartClusterAction:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'restart_mode': 'str',
        'instance_type': 'str'
    }

    attribute_map = {
        'restart_mode': 'restart_mode',
        'instance_type': 'instance_type'
    }

    def __init__(self, restart_mode=None, instance_type=None):
        r"""RestartClusterAction

        The model defined in huaweicloud sdk

        :param restart_mode: **参数解释**：重启方式。 **约束限制**：可选。full_restart 一次性重启集群全部节点，期间集群不可用； rolling_restart 逐个重启 instance_type 指定类型的节点，重启期间其余节点继续提供读写。 各引擎支持情况：hbase、doris、starrocks、clickhouse 均支持 rolling_restart（注意与规格变更接口不同， - 规格变更时 clickhouse 不支持滚动重启）。 **取值范围**：full_restart（全量重启）、rolling_restart（滚动重启）。 **默认取值**：full_restart。
        :type restart_mode: str
        :param instance_type: **参数解释**：滚动重启的目标节点类型，只重启该类型的节点，不涉及其他类型。 **约束限制**：restart_mode 为 rolling_restart 时必填；为 full_restart 或不传时该字段被忽略。 **取值范围**：hbase 为 hmaster、regionserver；doris 与 starrocks 为 frontend、backend； clickhouse 为 server、zookeeper。 **默认取值**：不涉及。
        :type instance_type: str
        """
        
        

        self._restart_mode = None
        self._instance_type = None
        self.discriminator = None

        if restart_mode is not None:
            self.restart_mode = restart_mode
        if instance_type is not None:
            self.instance_type = instance_type

    @property
    def restart_mode(self):
        r"""Gets the restart_mode of this RestartClusterAction.

        **参数解释**：重启方式。 **约束限制**：可选。full_restart 一次性重启集群全部节点，期间集群不可用； rolling_restart 逐个重启 instance_type 指定类型的节点，重启期间其余节点继续提供读写。 各引擎支持情况：hbase、doris、starrocks、clickhouse 均支持 rolling_restart（注意与规格变更接口不同， - 规格变更时 clickhouse 不支持滚动重启）。 **取值范围**：full_restart（全量重启）、rolling_restart（滚动重启）。 **默认取值**：full_restart。

        :return: The restart_mode of this RestartClusterAction.
        :rtype: str
        """
        return self._restart_mode

    @restart_mode.setter
    def restart_mode(self, restart_mode):
        r"""Sets the restart_mode of this RestartClusterAction.

        **参数解释**：重启方式。 **约束限制**：可选。full_restart 一次性重启集群全部节点，期间集群不可用； rolling_restart 逐个重启 instance_type 指定类型的节点，重启期间其余节点继续提供读写。 各引擎支持情况：hbase、doris、starrocks、clickhouse 均支持 rolling_restart（注意与规格变更接口不同， - 规格变更时 clickhouse 不支持滚动重启）。 **取值范围**：full_restart（全量重启）、rolling_restart（滚动重启）。 **默认取值**：full_restart。

        :param restart_mode: The restart_mode of this RestartClusterAction.
        :type restart_mode: str
        """
        self._restart_mode = restart_mode

    @property
    def instance_type(self):
        r"""Gets the instance_type of this RestartClusterAction.

        **参数解释**：滚动重启的目标节点类型，只重启该类型的节点，不涉及其他类型。 **约束限制**：restart_mode 为 rolling_restart 时必填；为 full_restart 或不传时该字段被忽略。 **取值范围**：hbase 为 hmaster、regionserver；doris 与 starrocks 为 frontend、backend； clickhouse 为 server、zookeeper。 **默认取值**：不涉及。

        :return: The instance_type of this RestartClusterAction.
        :rtype: str
        """
        return self._instance_type

    @instance_type.setter
    def instance_type(self, instance_type):
        r"""Sets the instance_type of this RestartClusterAction.

        **参数解释**：滚动重启的目标节点类型，只重启该类型的节点，不涉及其他类型。 **约束限制**：restart_mode 为 rolling_restart 时必填；为 full_restart 或不传时该字段被忽略。 **取值范围**：hbase 为 hmaster、regionserver；doris 与 starrocks 为 frontend、backend； clickhouse 为 server、zookeeper。 **默认取值**：不涉及。

        :param instance_type: The instance_type of this RestartClusterAction.
        :type instance_type: str
        """
        self._instance_type = instance_type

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
        if not isinstance(other, RestartClusterAction):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
