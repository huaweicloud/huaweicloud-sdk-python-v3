# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateClusterFlavorRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'target_flavor': 'str',
        'restart_mode': 'str'
    }

    attribute_map = {
        'target_flavor': 'target_flavor',
        'restart_mode': 'restart_mode'
    }

    def __init__(self, target_flavor=None, restart_mode=None):
        r"""UpdateClusterFlavorRequestBody

        The model defined in huaweicloud sdk

        :param target_flavor: **参数解释**：变更后的节点规格，例如8U32G。 **约束限制**：须为当前引擎支持的规格，非法取值返回错误。 **取值范围**：只能由英文字母和数字组成，且长度为1-255个字符。 **默认取值**：不涉及
        :type target_flavor: str
        :param restart_mode: **参数解释**：规格变更完成后的重启方式。 **约束限制**：不传默认full_restart。各引擎支持情况：ClickHouse仅支持full_restart。Doris、HBase、StarRocks支持rolling_restart。使用rolling_restart时受以下限制：存算分离模式（compute_storage_mode为cloud）不支持。 **取值范围**： - full_restart：一次性重启集群全部节点 - rolling_restart：逐节点重启，重启期间其余节点继续对外提供服务  **默认取值**：full_restart。
        :type restart_mode: str
        """
        
        

        self._target_flavor = None
        self._restart_mode = None
        self.discriminator = None

        self.target_flavor = target_flavor
        if restart_mode is not None:
            self.restart_mode = restart_mode

    @property
    def target_flavor(self):
        r"""Gets the target_flavor of this UpdateClusterFlavorRequestBody.

        **参数解释**：变更后的节点规格，例如8U32G。 **约束限制**：须为当前引擎支持的规格，非法取值返回错误。 **取值范围**：只能由英文字母和数字组成，且长度为1-255个字符。 **默认取值**：不涉及

        :return: The target_flavor of this UpdateClusterFlavorRequestBody.
        :rtype: str
        """
        return self._target_flavor

    @target_flavor.setter
    def target_flavor(self, target_flavor):
        r"""Sets the target_flavor of this UpdateClusterFlavorRequestBody.

        **参数解释**：变更后的节点规格，例如8U32G。 **约束限制**：须为当前引擎支持的规格，非法取值返回错误。 **取值范围**：只能由英文字母和数字组成，且长度为1-255个字符。 **默认取值**：不涉及

        :param target_flavor: The target_flavor of this UpdateClusterFlavorRequestBody.
        :type target_flavor: str
        """
        self._target_flavor = target_flavor

    @property
    def restart_mode(self):
        r"""Gets the restart_mode of this UpdateClusterFlavorRequestBody.

        **参数解释**：规格变更完成后的重启方式。 **约束限制**：不传默认full_restart。各引擎支持情况：ClickHouse仅支持full_restart。Doris、HBase、StarRocks支持rolling_restart。使用rolling_restart时受以下限制：存算分离模式（compute_storage_mode为cloud）不支持。 **取值范围**： - full_restart：一次性重启集群全部节点 - rolling_restart：逐节点重启，重启期间其余节点继续对外提供服务  **默认取值**：full_restart。

        :return: The restart_mode of this UpdateClusterFlavorRequestBody.
        :rtype: str
        """
        return self._restart_mode

    @restart_mode.setter
    def restart_mode(self, restart_mode):
        r"""Sets the restart_mode of this UpdateClusterFlavorRequestBody.

        **参数解释**：规格变更完成后的重启方式。 **约束限制**：不传默认full_restart。各引擎支持情况：ClickHouse仅支持full_restart。Doris、HBase、StarRocks支持rolling_restart。使用rolling_restart时受以下限制：存算分离模式（compute_storage_mode为cloud）不支持。 **取值范围**： - full_restart：一次性重启集群全部节点 - rolling_restart：逐节点重启，重启期间其余节点继续对外提供服务  **默认取值**：full_restart。

        :param restart_mode: The restart_mode of this UpdateClusterFlavorRequestBody.
        :type restart_mode: str
        """
        self._restart_mode = restart_mode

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
        if not isinstance(other, UpdateClusterFlavorRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
