# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class PoolAnnotationsCreation:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'os_modelarts_description': 'str',
        'os_modelarts_billing_mode': 'str',
        'os_modelarts_period_num': 'str',
        'os_modelarts_period_type': 'str',
        'os_modelarts_auto_renew': 'str',
        'os_modelarts_auto_pay': 'str',
        'os_modelarts_promotion_info': 'str',
        'os_modelarts_service_console_url': 'str',
        'os_modelarts_order_id': 'str',
        'os_modelarts_pool_scheduler_queue_strategy': 'str',
        'os_modelarts_pool_scheduler_queue_strategy_config': 'str',
        'os_modelarts_fee_install_mode': 'str'
    }

    attribute_map = {
        'os_modelarts_description': 'os.modelarts/description',
        'os_modelarts_billing_mode': 'os.modelarts/billing.mode',
        'os_modelarts_period_num': 'os.modelarts/period.num',
        'os_modelarts_period_type': 'os.modelarts/period.type',
        'os_modelarts_auto_renew': 'os.modelarts/auto.renew',
        'os_modelarts_auto_pay': 'os.modelarts/auto.pay',
        'os_modelarts_promotion_info': 'os.modelarts/promotion.info',
        'os_modelarts_service_console_url': 'os.modelarts/service.console.url',
        'os_modelarts_order_id': 'os.modelarts/order.id',
        'os_modelarts_pool_scheduler_queue_strategy': 'os.modelarts.pool/scheduler.queue.strategy',
        'os_modelarts_pool_scheduler_queue_strategy_config': 'os.modelarts.pool/scheduler.queue.strategy.config',
        'os_modelarts_fee_install_mode': 'os.modelarts/fee.install.mode'
    }

    def __init__(self, os_modelarts_description=None, os_modelarts_billing_mode=None, os_modelarts_period_num=None, os_modelarts_period_type=None, os_modelarts_auto_renew=None, os_modelarts_auto_pay=None, os_modelarts_promotion_info=None, os_modelarts_service_console_url=None, os_modelarts_order_id=None, os_modelarts_pool_scheduler_queue_strategy=None, os_modelarts_pool_scheduler_queue_strategy_config=None, os_modelarts_fee_install_mode=None):
        r"""PoolAnnotationsCreation

        The model defined in huaweicloud sdk

        :param os_modelarts_description: **参数解释**：资源池的描述信息。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。
        :type os_modelarts_description: str
        :param os_modelarts_billing_mode: **参数解释**：计费模式。 **约束限制**：不涉及。 **取值范围**：可选值如下： - 0：按需计费 - 1：包周期计费 **默认取值**：不涉及。
        :type os_modelarts_billing_mode: str
        :param os_modelarts_period_num: **参数解释**：包周期订购周期，比如2。当计费模式为包周期时该参数必传。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。
        :type os_modelarts_period_num: str
        :param os_modelarts_period_type: **参数解释**：包周期订购类型。当计费模式为包周期时该参数必传。 **约束限制**：不涉及。 **取值范围**：可选值如下： - 2：月 - 3：年 **默认取值**：不涉及。
        :type os_modelarts_period_type: str
        :param os_modelarts_auto_renew: **参数解释**：是否自动续费。 **约束限制**：不涉及。 **取值范围**：可选值如下： - 0：不自动续费  - 1：自动续费 **默认取值**：0。
        :type os_modelarts_auto_renew: str
        :param os_modelarts_auto_pay: **参数解释**：是否自动付费，仅在用户购买包周期资源时生效。 **约束限制**：不涉及。 **取值范围**：可选值如下： - true：自动付费 - false：手动付费，默认值 **默认取值**：不涉及。
        :type os_modelarts_auto_pay: str
        :param os_modelarts_promotion_info: **参数解释**：用户在cbc选择的折扣信息。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。
        :type os_modelarts_promotion_info: str
        :param os_modelarts_service_console_url: **参数解释**：订购订单支付完成后跳转的url地址。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。
        :type os_modelarts_service_console_url: str
        :param os_modelarts_order_id: **参数解释**：订单id，包周期资源池创建或者计费模式变更的时候该参数必需。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。
        :type os_modelarts_order_id: str
        :param os_modelarts_pool_scheduler_queue_strategy: **参数解释**：资源池的调度算法。 **约束限制**：不涉及。 **取值范围**：可选值如下： - FIFO：先进先出，默认值 - Range：遍历调度 - Step: 阶梯轮询 - Rank: 分级调度 **默认取值**：FIFO。
        :type os_modelarts_pool_scheduler_queue_strategy: str
        :param os_modelarts_pool_scheduler_queue_strategy_config: **参数解释**：资源池的调度策略配置。 **约束限制**：仅当调度策略为Step或Rank时生效。 **取值范围**：Json字符串，自行配置，示例如下： - Step: {\&quot;step_config\&quot;:{\&quot;timeout\&quot;:300}} - Rank: {\&quot;rank_config\&quot;:[{\&quot;max_priority\&quot;:3,\&quot;min_priority\&quot;:3,\&quot;rank_strategy\&quot;:\&quot;Step\&quot;,\&quot;step_config\&quot;:{\&quot;timeout\&quot;:300}},{\&quot;max_priority\&quot;:2,\&quot;min_priority\&quot;:1,\&quot;rank_strategy\&quot;:\&quot;Range\&quot;}]} **默认取值**：不涉及。
        :type os_modelarts_pool_scheduler_queue_strategy_config: str
        :param os_modelarts_fee_install_mode: **参数解释**：包周期资源池购买策略。 **约束限制**：包周期包多年，当前只支持零预付。 **取值范围**：ZERO_PAY **默认取值**：不涉及。
        :type os_modelarts_fee_install_mode: str
        """
        
        

        self._os_modelarts_description = None
        self._os_modelarts_billing_mode = None
        self._os_modelarts_period_num = None
        self._os_modelarts_period_type = None
        self._os_modelarts_auto_renew = None
        self._os_modelarts_auto_pay = None
        self._os_modelarts_promotion_info = None
        self._os_modelarts_service_console_url = None
        self._os_modelarts_order_id = None
        self._os_modelarts_pool_scheduler_queue_strategy = None
        self._os_modelarts_pool_scheduler_queue_strategy_config = None
        self._os_modelarts_fee_install_mode = None
        self.discriminator = None

        if os_modelarts_description is not None:
            self.os_modelarts_description = os_modelarts_description
        if os_modelarts_billing_mode is not None:
            self.os_modelarts_billing_mode = os_modelarts_billing_mode
        if os_modelarts_period_num is not None:
            self.os_modelarts_period_num = os_modelarts_period_num
        if os_modelarts_period_type is not None:
            self.os_modelarts_period_type = os_modelarts_period_type
        if os_modelarts_auto_renew is not None:
            self.os_modelarts_auto_renew = os_modelarts_auto_renew
        if os_modelarts_auto_pay is not None:
            self.os_modelarts_auto_pay = os_modelarts_auto_pay
        if os_modelarts_promotion_info is not None:
            self.os_modelarts_promotion_info = os_modelarts_promotion_info
        if os_modelarts_service_console_url is not None:
            self.os_modelarts_service_console_url = os_modelarts_service_console_url
        if os_modelarts_order_id is not None:
            self.os_modelarts_order_id = os_modelarts_order_id
        if os_modelarts_pool_scheduler_queue_strategy is not None:
            self.os_modelarts_pool_scheduler_queue_strategy = os_modelarts_pool_scheduler_queue_strategy
        if os_modelarts_pool_scheduler_queue_strategy_config is not None:
            self.os_modelarts_pool_scheduler_queue_strategy_config = os_modelarts_pool_scheduler_queue_strategy_config
        if os_modelarts_fee_install_mode is not None:
            self.os_modelarts_fee_install_mode = os_modelarts_fee_install_mode

    @property
    def os_modelarts_description(self):
        r"""Gets the os_modelarts_description of this PoolAnnotationsCreation.

        **参数解释**：资源池的描述信息。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :return: The os_modelarts_description of this PoolAnnotationsCreation.
        :rtype: str
        """
        return self._os_modelarts_description

    @os_modelarts_description.setter
    def os_modelarts_description(self, os_modelarts_description):
        r"""Sets the os_modelarts_description of this PoolAnnotationsCreation.

        **参数解释**：资源池的描述信息。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :param os_modelarts_description: The os_modelarts_description of this PoolAnnotationsCreation.
        :type os_modelarts_description: str
        """
        self._os_modelarts_description = os_modelarts_description

    @property
    def os_modelarts_billing_mode(self):
        r"""Gets the os_modelarts_billing_mode of this PoolAnnotationsCreation.

        **参数解释**：计费模式。 **约束限制**：不涉及。 **取值范围**：可选值如下： - 0：按需计费 - 1：包周期计费 **默认取值**：不涉及。

        :return: The os_modelarts_billing_mode of this PoolAnnotationsCreation.
        :rtype: str
        """
        return self._os_modelarts_billing_mode

    @os_modelarts_billing_mode.setter
    def os_modelarts_billing_mode(self, os_modelarts_billing_mode):
        r"""Sets the os_modelarts_billing_mode of this PoolAnnotationsCreation.

        **参数解释**：计费模式。 **约束限制**：不涉及。 **取值范围**：可选值如下： - 0：按需计费 - 1：包周期计费 **默认取值**：不涉及。

        :param os_modelarts_billing_mode: The os_modelarts_billing_mode of this PoolAnnotationsCreation.
        :type os_modelarts_billing_mode: str
        """
        self._os_modelarts_billing_mode = os_modelarts_billing_mode

    @property
    def os_modelarts_period_num(self):
        r"""Gets the os_modelarts_period_num of this PoolAnnotationsCreation.

        **参数解释**：包周期订购周期，比如2。当计费模式为包周期时该参数必传。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :return: The os_modelarts_period_num of this PoolAnnotationsCreation.
        :rtype: str
        """
        return self._os_modelarts_period_num

    @os_modelarts_period_num.setter
    def os_modelarts_period_num(self, os_modelarts_period_num):
        r"""Sets the os_modelarts_period_num of this PoolAnnotationsCreation.

        **参数解释**：包周期订购周期，比如2。当计费模式为包周期时该参数必传。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :param os_modelarts_period_num: The os_modelarts_period_num of this PoolAnnotationsCreation.
        :type os_modelarts_period_num: str
        """
        self._os_modelarts_period_num = os_modelarts_period_num

    @property
    def os_modelarts_period_type(self):
        r"""Gets the os_modelarts_period_type of this PoolAnnotationsCreation.

        **参数解释**：包周期订购类型。当计费模式为包周期时该参数必传。 **约束限制**：不涉及。 **取值范围**：可选值如下： - 2：月 - 3：年 **默认取值**：不涉及。

        :return: The os_modelarts_period_type of this PoolAnnotationsCreation.
        :rtype: str
        """
        return self._os_modelarts_period_type

    @os_modelarts_period_type.setter
    def os_modelarts_period_type(self, os_modelarts_period_type):
        r"""Sets the os_modelarts_period_type of this PoolAnnotationsCreation.

        **参数解释**：包周期订购类型。当计费模式为包周期时该参数必传。 **约束限制**：不涉及。 **取值范围**：可选值如下： - 2：月 - 3：年 **默认取值**：不涉及。

        :param os_modelarts_period_type: The os_modelarts_period_type of this PoolAnnotationsCreation.
        :type os_modelarts_period_type: str
        """
        self._os_modelarts_period_type = os_modelarts_period_type

    @property
    def os_modelarts_auto_renew(self):
        r"""Gets the os_modelarts_auto_renew of this PoolAnnotationsCreation.

        **参数解释**：是否自动续费。 **约束限制**：不涉及。 **取值范围**：可选值如下： - 0：不自动续费  - 1：自动续费 **默认取值**：0。

        :return: The os_modelarts_auto_renew of this PoolAnnotationsCreation.
        :rtype: str
        """
        return self._os_modelarts_auto_renew

    @os_modelarts_auto_renew.setter
    def os_modelarts_auto_renew(self, os_modelarts_auto_renew):
        r"""Sets the os_modelarts_auto_renew of this PoolAnnotationsCreation.

        **参数解释**：是否自动续费。 **约束限制**：不涉及。 **取值范围**：可选值如下： - 0：不自动续费  - 1：自动续费 **默认取值**：0。

        :param os_modelarts_auto_renew: The os_modelarts_auto_renew of this PoolAnnotationsCreation.
        :type os_modelarts_auto_renew: str
        """
        self._os_modelarts_auto_renew = os_modelarts_auto_renew

    @property
    def os_modelarts_auto_pay(self):
        r"""Gets the os_modelarts_auto_pay of this PoolAnnotationsCreation.

        **参数解释**：是否自动付费，仅在用户购买包周期资源时生效。 **约束限制**：不涉及。 **取值范围**：可选值如下： - true：自动付费 - false：手动付费，默认值 **默认取值**：不涉及。

        :return: The os_modelarts_auto_pay of this PoolAnnotationsCreation.
        :rtype: str
        """
        return self._os_modelarts_auto_pay

    @os_modelarts_auto_pay.setter
    def os_modelarts_auto_pay(self, os_modelarts_auto_pay):
        r"""Sets the os_modelarts_auto_pay of this PoolAnnotationsCreation.

        **参数解释**：是否自动付费，仅在用户购买包周期资源时生效。 **约束限制**：不涉及。 **取值范围**：可选值如下： - true：自动付费 - false：手动付费，默认值 **默认取值**：不涉及。

        :param os_modelarts_auto_pay: The os_modelarts_auto_pay of this PoolAnnotationsCreation.
        :type os_modelarts_auto_pay: str
        """
        self._os_modelarts_auto_pay = os_modelarts_auto_pay

    @property
    def os_modelarts_promotion_info(self):
        r"""Gets the os_modelarts_promotion_info of this PoolAnnotationsCreation.

        **参数解释**：用户在cbc选择的折扣信息。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :return: The os_modelarts_promotion_info of this PoolAnnotationsCreation.
        :rtype: str
        """
        return self._os_modelarts_promotion_info

    @os_modelarts_promotion_info.setter
    def os_modelarts_promotion_info(self, os_modelarts_promotion_info):
        r"""Sets the os_modelarts_promotion_info of this PoolAnnotationsCreation.

        **参数解释**：用户在cbc选择的折扣信息。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :param os_modelarts_promotion_info: The os_modelarts_promotion_info of this PoolAnnotationsCreation.
        :type os_modelarts_promotion_info: str
        """
        self._os_modelarts_promotion_info = os_modelarts_promotion_info

    @property
    def os_modelarts_service_console_url(self):
        r"""Gets the os_modelarts_service_console_url of this PoolAnnotationsCreation.

        **参数解释**：订购订单支付完成后跳转的url地址。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :return: The os_modelarts_service_console_url of this PoolAnnotationsCreation.
        :rtype: str
        """
        return self._os_modelarts_service_console_url

    @os_modelarts_service_console_url.setter
    def os_modelarts_service_console_url(self, os_modelarts_service_console_url):
        r"""Sets the os_modelarts_service_console_url of this PoolAnnotationsCreation.

        **参数解释**：订购订单支付完成后跳转的url地址。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :param os_modelarts_service_console_url: The os_modelarts_service_console_url of this PoolAnnotationsCreation.
        :type os_modelarts_service_console_url: str
        """
        self._os_modelarts_service_console_url = os_modelarts_service_console_url

    @property
    def os_modelarts_order_id(self):
        r"""Gets the os_modelarts_order_id of this PoolAnnotationsCreation.

        **参数解释**：订单id，包周期资源池创建或者计费模式变更的时候该参数必需。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :return: The os_modelarts_order_id of this PoolAnnotationsCreation.
        :rtype: str
        """
        return self._os_modelarts_order_id

    @os_modelarts_order_id.setter
    def os_modelarts_order_id(self, os_modelarts_order_id):
        r"""Sets the os_modelarts_order_id of this PoolAnnotationsCreation.

        **参数解释**：订单id，包周期资源池创建或者计费模式变更的时候该参数必需。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :param os_modelarts_order_id: The os_modelarts_order_id of this PoolAnnotationsCreation.
        :type os_modelarts_order_id: str
        """
        self._os_modelarts_order_id = os_modelarts_order_id

    @property
    def os_modelarts_pool_scheduler_queue_strategy(self):
        r"""Gets the os_modelarts_pool_scheduler_queue_strategy of this PoolAnnotationsCreation.

        **参数解释**：资源池的调度算法。 **约束限制**：不涉及。 **取值范围**：可选值如下： - FIFO：先进先出，默认值 - Range：遍历调度 - Step: 阶梯轮询 - Rank: 分级调度 **默认取值**：FIFO。

        :return: The os_modelarts_pool_scheduler_queue_strategy of this PoolAnnotationsCreation.
        :rtype: str
        """
        return self._os_modelarts_pool_scheduler_queue_strategy

    @os_modelarts_pool_scheduler_queue_strategy.setter
    def os_modelarts_pool_scheduler_queue_strategy(self, os_modelarts_pool_scheduler_queue_strategy):
        r"""Sets the os_modelarts_pool_scheduler_queue_strategy of this PoolAnnotationsCreation.

        **参数解释**：资源池的调度算法。 **约束限制**：不涉及。 **取值范围**：可选值如下： - FIFO：先进先出，默认值 - Range：遍历调度 - Step: 阶梯轮询 - Rank: 分级调度 **默认取值**：FIFO。

        :param os_modelarts_pool_scheduler_queue_strategy: The os_modelarts_pool_scheduler_queue_strategy of this PoolAnnotationsCreation.
        :type os_modelarts_pool_scheduler_queue_strategy: str
        """
        self._os_modelarts_pool_scheduler_queue_strategy = os_modelarts_pool_scheduler_queue_strategy

    @property
    def os_modelarts_pool_scheduler_queue_strategy_config(self):
        r"""Gets the os_modelarts_pool_scheduler_queue_strategy_config of this PoolAnnotationsCreation.

        **参数解释**：资源池的调度策略配置。 **约束限制**：仅当调度策略为Step或Rank时生效。 **取值范围**：Json字符串，自行配置，示例如下： - Step: {\"step_config\":{\"timeout\":300}} - Rank: {\"rank_config\":[{\"max_priority\":3,\"min_priority\":3,\"rank_strategy\":\"Step\",\"step_config\":{\"timeout\":300}},{\"max_priority\":2,\"min_priority\":1,\"rank_strategy\":\"Range\"}]} **默认取值**：不涉及。

        :return: The os_modelarts_pool_scheduler_queue_strategy_config of this PoolAnnotationsCreation.
        :rtype: str
        """
        return self._os_modelarts_pool_scheduler_queue_strategy_config

    @os_modelarts_pool_scheduler_queue_strategy_config.setter
    def os_modelarts_pool_scheduler_queue_strategy_config(self, os_modelarts_pool_scheduler_queue_strategy_config):
        r"""Sets the os_modelarts_pool_scheduler_queue_strategy_config of this PoolAnnotationsCreation.

        **参数解释**：资源池的调度策略配置。 **约束限制**：仅当调度策略为Step或Rank时生效。 **取值范围**：Json字符串，自行配置，示例如下： - Step: {\"step_config\":{\"timeout\":300}} - Rank: {\"rank_config\":[{\"max_priority\":3,\"min_priority\":3,\"rank_strategy\":\"Step\",\"step_config\":{\"timeout\":300}},{\"max_priority\":2,\"min_priority\":1,\"rank_strategy\":\"Range\"}]} **默认取值**：不涉及。

        :param os_modelarts_pool_scheduler_queue_strategy_config: The os_modelarts_pool_scheduler_queue_strategy_config of this PoolAnnotationsCreation.
        :type os_modelarts_pool_scheduler_queue_strategy_config: str
        """
        self._os_modelarts_pool_scheduler_queue_strategy_config = os_modelarts_pool_scheduler_queue_strategy_config

    @property
    def os_modelarts_fee_install_mode(self):
        r"""Gets the os_modelarts_fee_install_mode of this PoolAnnotationsCreation.

        **参数解释**：包周期资源池购买策略。 **约束限制**：包周期包多年，当前只支持零预付。 **取值范围**：ZERO_PAY **默认取值**：不涉及。

        :return: The os_modelarts_fee_install_mode of this PoolAnnotationsCreation.
        :rtype: str
        """
        return self._os_modelarts_fee_install_mode

    @os_modelarts_fee_install_mode.setter
    def os_modelarts_fee_install_mode(self, os_modelarts_fee_install_mode):
        r"""Sets the os_modelarts_fee_install_mode of this PoolAnnotationsCreation.

        **参数解释**：包周期资源池购买策略。 **约束限制**：包周期包多年，当前只支持零预付。 **取值范围**：ZERO_PAY **默认取值**：不涉及。

        :param os_modelarts_fee_install_mode: The os_modelarts_fee_install_mode of this PoolAnnotationsCreation.
        :type os_modelarts_fee_install_mode: str
        """
        self._os_modelarts_fee_install_mode = os_modelarts_fee_install_mode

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
        if not isinstance(other, PoolAnnotationsCreation):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
