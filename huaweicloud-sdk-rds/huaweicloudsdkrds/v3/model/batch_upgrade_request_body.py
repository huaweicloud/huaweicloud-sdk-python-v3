# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BatchUpgradeRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'instance_ids': 'list[str]',
        'target_version': 'str',
        'delay': 'bool'
    }

    attribute_map = {
        'instance_ids': 'instance_ids',
        'target_version': 'target_version',
        'delay': 'delay'
    }

    def __init__(self, instance_ids=None, target_version=None, delay=None):
        r"""BatchUpgradeRequestBody

        The model defined in huaweicloud sdk

        :param instance_ids: **参数解释**： 待升级的实例ID列表。 **约束限制**： 单次最多 50 个实例。 **取值范围**： 实例ID，长度为 36 个字符。 **默认取值**： 无。
        :type instance_ids: list[str]
        :param target_version: **参数解释**： 目标小版本号。 **约束限制**： 仅 RDS for PostgreSQL 实例支持；仅当实例支持指定小版本升级时生效。 **取值范围**： 格式为 x.y.z，例如 16.6.241100。 **默认取值**： 不传时默认升级到当前大版本的最新小版本。
        :type target_version: str
        :param delay: **参数解释**： 是否延迟升级。 **取值范围**： - true：在可维护时间段内升级。 - false：立即升级。 **默认取值**： false。
        :type delay: bool
        """
        
        

        self._instance_ids = None
        self._target_version = None
        self._delay = None
        self.discriminator = None

        self.instance_ids = instance_ids
        if target_version is not None:
            self.target_version = target_version
        if delay is not None:
            self.delay = delay

    @property
    def instance_ids(self):
        r"""Gets the instance_ids of this BatchUpgradeRequestBody.

        **参数解释**： 待升级的实例ID列表。 **约束限制**： 单次最多 50 个实例。 **取值范围**： 实例ID，长度为 36 个字符。 **默认取值**： 无。

        :return: The instance_ids of this BatchUpgradeRequestBody.
        :rtype: list[str]
        """
        return self._instance_ids

    @instance_ids.setter
    def instance_ids(self, instance_ids):
        r"""Sets the instance_ids of this BatchUpgradeRequestBody.

        **参数解释**： 待升级的实例ID列表。 **约束限制**： 单次最多 50 个实例。 **取值范围**： 实例ID，长度为 36 个字符。 **默认取值**： 无。

        :param instance_ids: The instance_ids of this BatchUpgradeRequestBody.
        :type instance_ids: list[str]
        """
        self._instance_ids = instance_ids

    @property
    def target_version(self):
        r"""Gets the target_version of this BatchUpgradeRequestBody.

        **参数解释**： 目标小版本号。 **约束限制**： 仅 RDS for PostgreSQL 实例支持；仅当实例支持指定小版本升级时生效。 **取值范围**： 格式为 x.y.z，例如 16.6.241100。 **默认取值**： 不传时默认升级到当前大版本的最新小版本。

        :return: The target_version of this BatchUpgradeRequestBody.
        :rtype: str
        """
        return self._target_version

    @target_version.setter
    def target_version(self, target_version):
        r"""Sets the target_version of this BatchUpgradeRequestBody.

        **参数解释**： 目标小版本号。 **约束限制**： 仅 RDS for PostgreSQL 实例支持；仅当实例支持指定小版本升级时生效。 **取值范围**： 格式为 x.y.z，例如 16.6.241100。 **默认取值**： 不传时默认升级到当前大版本的最新小版本。

        :param target_version: The target_version of this BatchUpgradeRequestBody.
        :type target_version: str
        """
        self._target_version = target_version

    @property
    def delay(self):
        r"""Gets the delay of this BatchUpgradeRequestBody.

        **参数解释**： 是否延迟升级。 **取值范围**： - true：在可维护时间段内升级。 - false：立即升级。 **默认取值**： false。

        :return: The delay of this BatchUpgradeRequestBody.
        :rtype: bool
        """
        return self._delay

    @delay.setter
    def delay(self, delay):
        r"""Sets the delay of this BatchUpgradeRequestBody.

        **参数解释**： 是否延迟升级。 **取值范围**： - true：在可维护时间段内升级。 - false：立即升级。 **默认取值**： false。

        :param delay: The delay of this BatchUpgradeRequestBody.
        :type delay: bool
        """
        self._delay = delay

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
        if not isinstance(other, BatchUpgradeRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
