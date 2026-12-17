# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class NodeStatus:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'phase': 'str',
        'az': 'str',
        'private_ip': 'str',
        'private_ip_v6': 'str',
        'resources': 'NodeResource',
        'available_resources': 'NodeResource',
        'remaining_resources': 'NodeResource',
        'abnormal_reason': 'str',
        'workload_count': 'int',
        'workload_count_by_batch': 'int',
        'workload_count_by_spod': 'int',
        'fragment_cards': 'str',
        'fragment_cards_by_batch': 'str',
        'fragment_cards_by_spod': 'str',
        'plugins': 'list[NodePluginCondition]',
        'driver': 'NodeDriverStatus',
        'os': 'Osvo',
        'taints': 'list[Taint]',
        'root_volume': 'VolumeVO',
        'data_volumes': 'list[VolumeVO]',
        'unschedulable': 'bool',
        'faults': 'list[NodeFault]'
    }

    attribute_map = {
        'phase': 'phase',
        'az': 'az',
        'private_ip': 'privateIp',
        'private_ip_v6': 'privateIpV6',
        'resources': 'resources',
        'available_resources': 'availableResources',
        'remaining_resources': 'remainingResources',
        'abnormal_reason': 'abnormalReason',
        'workload_count': 'workloadCount',
        'workload_count_by_batch': 'workloadCountByBatch',
        'workload_count_by_spod': 'workloadCountBySpod',
        'fragment_cards': 'fragmentCards',
        'fragment_cards_by_batch': 'fragmentCardsByBatch',
        'fragment_cards_by_spod': 'fragmentCardsBySpod',
        'plugins': 'plugins',
        'driver': 'driver',
        'os': 'os',
        'taints': 'taints',
        'root_volume': 'rootVolume',
        'data_volumes': 'dataVolumes',
        'unschedulable': 'unschedulable',
        'faults': 'faults'
    }

    def __init__(self, phase=None, az=None, private_ip=None, private_ip_v6=None, resources=None, available_resources=None, remaining_resources=None, abnormal_reason=None, workload_count=None, workload_count_by_batch=None, workload_count_by_spod=None, fragment_cards=None, fragment_cards_by_batch=None, fragment_cards_by_spod=None, plugins=None, driver=None, os=None, taints=None, root_volume=None, data_volumes=None, unschedulable=None, faults=None):
        r"""NodeStatus

        The model defined in huaweicloud sdk

        :param phase: **参数解释**：节点当前状态。 **取值范围**：可选值如下： - Available：节点可用。 - Creating：节点创建中。 - Deleting：节点删除中。 - Abnormal：节点异常。 - Checking: 节点自检中。
        :type phase: str
        :param az: **参数解释**：节点所在的az。 **取值范围**：不涉及。
        :type az: str
        :param private_ip: **参数解释**：节点的IP地址。 **取值范围**：不涉及。
        :type private_ip: str
        :param private_ip_v6: **参数解释**：节点的IPV6地址。 **取值范围**：不涉及。
        :type private_ip_v6: str
        :param resources: 
        :type resources: :class:`huaweicloudsdkmodelarts.v1.NodeResource`
        :param available_resources: 
        :type available_resources: :class:`huaweicloudsdkmodelarts.v1.NodeResource`
        :param remaining_resources: 
        :type remaining_resources: :class:`huaweicloudsdkmodelarts.v1.NodeResource`
        :param abnormal_reason: 节点异常原因。
        :type abnormal_reason: str
        :param workload_count: 节点上运行中的工作负载数量。
        :type workload_count: int
        :param workload_count_by_batch: 同一批次超节点内节点上运行中的工作负载数量总和。
        :type workload_count_by_batch: int
        :param workload_count_by_spod: 同一批次超节点内同一Slice内节点上运行中的工作负载数量总和。
        :type workload_count_by_spod: int
        :param fragment_cards: 碎片NPU/GPU卡数，节点上使用部分NPU/GPU卡，剩余未使用的卡计入碎片卡数，节点未被使用NPU/GPU的情况不计入碎片卡数。
        :type fragment_cards: str
        :param fragment_cards_by_batch: 同一批次超节点内节点碎片总和。
        :type fragment_cards_by_batch: str
        :param fragment_cards_by_spod: 同一批次超节点内同一Slice内节点碎片总和。
        :type fragment_cards_by_spod: str
        :param plugins: **参数解释**：节点上的插件状态信息。
        :type plugins: list[:class:`huaweicloudsdkmodelarts.v1.NodePluginCondition`]
        :param driver: 
        :type driver: :class:`huaweicloudsdkmodelarts.v1.NodeDriverStatus`
        :param os: 
        :type os: :class:`huaweicloudsdkmodelarts.v1.Osvo`
        :param taints: **参数解释**：节点上存在的污点。
        :type taints: list[:class:`huaweicloudsdkmodelarts.v1.Taint`]
        :param root_volume: 
        :type root_volume: :class:`huaweicloudsdkmodelarts.v1.VolumeVO`
        :param data_volumes: **参数解释**：节点上挂载的数据盘。
        :type data_volumes: list[:class:`huaweicloudsdkmodelarts.v1.VolumeVO`]
        :param unschedulable: **参数解释**：节点被调度开关，用于控制是否接受新作业调度。 **取值范围**：可选值如下： - False：默认值，节点可正常调度。 - True：节点不可调度。
        :type unschedulable: bool
        :param faults: **参数解释**：节点故障信息
        :type faults: list[:class:`huaweicloudsdkmodelarts.v1.NodeFault`]
        """
        
        

        self._phase = None
        self._az = None
        self._private_ip = None
        self._private_ip_v6 = None
        self._resources = None
        self._available_resources = None
        self._remaining_resources = None
        self._abnormal_reason = None
        self._workload_count = None
        self._workload_count_by_batch = None
        self._workload_count_by_spod = None
        self._fragment_cards = None
        self._fragment_cards_by_batch = None
        self._fragment_cards_by_spod = None
        self._plugins = None
        self._driver = None
        self._os = None
        self._taints = None
        self._root_volume = None
        self._data_volumes = None
        self._unschedulable = None
        self._faults = None
        self.discriminator = None

        self.phase = phase
        if az is not None:
            self.az = az
        if private_ip is not None:
            self.private_ip = private_ip
        if private_ip_v6 is not None:
            self.private_ip_v6 = private_ip_v6
        self.resources = resources
        self.available_resources = available_resources
        if remaining_resources is not None:
            self.remaining_resources = remaining_resources
        if abnormal_reason is not None:
            self.abnormal_reason = abnormal_reason
        if workload_count is not None:
            self.workload_count = workload_count
        if workload_count_by_batch is not None:
            self.workload_count_by_batch = workload_count_by_batch
        if workload_count_by_spod is not None:
            self.workload_count_by_spod = workload_count_by_spod
        if fragment_cards is not None:
            self.fragment_cards = fragment_cards
        if fragment_cards_by_batch is not None:
            self.fragment_cards_by_batch = fragment_cards_by_batch
        if fragment_cards_by_spod is not None:
            self.fragment_cards_by_spod = fragment_cards_by_spod
        if plugins is not None:
            self.plugins = plugins
        if driver is not None:
            self.driver = driver
        if os is not None:
            self.os = os
        if taints is not None:
            self.taints = taints
        if root_volume is not None:
            self.root_volume = root_volume
        if data_volumes is not None:
            self.data_volumes = data_volumes
        if unschedulable is not None:
            self.unschedulable = unschedulable
        if faults is not None:
            self.faults = faults

    @property
    def phase(self):
        r"""Gets the phase of this NodeStatus.

        **参数解释**：节点当前状态。 **取值范围**：可选值如下： - Available：节点可用。 - Creating：节点创建中。 - Deleting：节点删除中。 - Abnormal：节点异常。 - Checking: 节点自检中。

        :return: The phase of this NodeStatus.
        :rtype: str
        """
        return self._phase

    @phase.setter
    def phase(self, phase):
        r"""Sets the phase of this NodeStatus.

        **参数解释**：节点当前状态。 **取值范围**：可选值如下： - Available：节点可用。 - Creating：节点创建中。 - Deleting：节点删除中。 - Abnormal：节点异常。 - Checking: 节点自检中。

        :param phase: The phase of this NodeStatus.
        :type phase: str
        """
        self._phase = phase

    @property
    def az(self):
        r"""Gets the az of this NodeStatus.

        **参数解释**：节点所在的az。 **取值范围**：不涉及。

        :return: The az of this NodeStatus.
        :rtype: str
        """
        return self._az

    @az.setter
    def az(self, az):
        r"""Sets the az of this NodeStatus.

        **参数解释**：节点所在的az。 **取值范围**：不涉及。

        :param az: The az of this NodeStatus.
        :type az: str
        """
        self._az = az

    @property
    def private_ip(self):
        r"""Gets the private_ip of this NodeStatus.

        **参数解释**：节点的IP地址。 **取值范围**：不涉及。

        :return: The private_ip of this NodeStatus.
        :rtype: str
        """
        return self._private_ip

    @private_ip.setter
    def private_ip(self, private_ip):
        r"""Sets the private_ip of this NodeStatus.

        **参数解释**：节点的IP地址。 **取值范围**：不涉及。

        :param private_ip: The private_ip of this NodeStatus.
        :type private_ip: str
        """
        self._private_ip = private_ip

    @property
    def private_ip_v6(self):
        r"""Gets the private_ip_v6 of this NodeStatus.

        **参数解释**：节点的IPV6地址。 **取值范围**：不涉及。

        :return: The private_ip_v6 of this NodeStatus.
        :rtype: str
        """
        return self._private_ip_v6

    @private_ip_v6.setter
    def private_ip_v6(self, private_ip_v6):
        r"""Sets the private_ip_v6 of this NodeStatus.

        **参数解释**：节点的IPV6地址。 **取值范围**：不涉及。

        :param private_ip_v6: The private_ip_v6 of this NodeStatus.
        :type private_ip_v6: str
        """
        self._private_ip_v6 = private_ip_v6

    @property
    def resources(self):
        r"""Gets the resources of this NodeStatus.

        :return: The resources of this NodeStatus.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.NodeResource`
        """
        return self._resources

    @resources.setter
    def resources(self, resources):
        r"""Sets the resources of this NodeStatus.

        :param resources: The resources of this NodeStatus.
        :type resources: :class:`huaweicloudsdkmodelarts.v1.NodeResource`
        """
        self._resources = resources

    @property
    def available_resources(self):
        r"""Gets the available_resources of this NodeStatus.

        :return: The available_resources of this NodeStatus.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.NodeResource`
        """
        return self._available_resources

    @available_resources.setter
    def available_resources(self, available_resources):
        r"""Sets the available_resources of this NodeStatus.

        :param available_resources: The available_resources of this NodeStatus.
        :type available_resources: :class:`huaweicloudsdkmodelarts.v1.NodeResource`
        """
        self._available_resources = available_resources

    @property
    def remaining_resources(self):
        r"""Gets the remaining_resources of this NodeStatus.

        :return: The remaining_resources of this NodeStatus.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.NodeResource`
        """
        return self._remaining_resources

    @remaining_resources.setter
    def remaining_resources(self, remaining_resources):
        r"""Sets the remaining_resources of this NodeStatus.

        :param remaining_resources: The remaining_resources of this NodeStatus.
        :type remaining_resources: :class:`huaweicloudsdkmodelarts.v1.NodeResource`
        """
        self._remaining_resources = remaining_resources

    @property
    def abnormal_reason(self):
        r"""Gets the abnormal_reason of this NodeStatus.

        节点异常原因。

        :return: The abnormal_reason of this NodeStatus.
        :rtype: str
        """
        return self._abnormal_reason

    @abnormal_reason.setter
    def abnormal_reason(self, abnormal_reason):
        r"""Sets the abnormal_reason of this NodeStatus.

        节点异常原因。

        :param abnormal_reason: The abnormal_reason of this NodeStatus.
        :type abnormal_reason: str
        """
        self._abnormal_reason = abnormal_reason

    @property
    def workload_count(self):
        r"""Gets the workload_count of this NodeStatus.

        节点上运行中的工作负载数量。

        :return: The workload_count of this NodeStatus.
        :rtype: int
        """
        return self._workload_count

    @workload_count.setter
    def workload_count(self, workload_count):
        r"""Sets the workload_count of this NodeStatus.

        节点上运行中的工作负载数量。

        :param workload_count: The workload_count of this NodeStatus.
        :type workload_count: int
        """
        self._workload_count = workload_count

    @property
    def workload_count_by_batch(self):
        r"""Gets the workload_count_by_batch of this NodeStatus.

        同一批次超节点内节点上运行中的工作负载数量总和。

        :return: The workload_count_by_batch of this NodeStatus.
        :rtype: int
        """
        return self._workload_count_by_batch

    @workload_count_by_batch.setter
    def workload_count_by_batch(self, workload_count_by_batch):
        r"""Sets the workload_count_by_batch of this NodeStatus.

        同一批次超节点内节点上运行中的工作负载数量总和。

        :param workload_count_by_batch: The workload_count_by_batch of this NodeStatus.
        :type workload_count_by_batch: int
        """
        self._workload_count_by_batch = workload_count_by_batch

    @property
    def workload_count_by_spod(self):
        r"""Gets the workload_count_by_spod of this NodeStatus.

        同一批次超节点内同一Slice内节点上运行中的工作负载数量总和。

        :return: The workload_count_by_spod of this NodeStatus.
        :rtype: int
        """
        return self._workload_count_by_spod

    @workload_count_by_spod.setter
    def workload_count_by_spod(self, workload_count_by_spod):
        r"""Sets the workload_count_by_spod of this NodeStatus.

        同一批次超节点内同一Slice内节点上运行中的工作负载数量总和。

        :param workload_count_by_spod: The workload_count_by_spod of this NodeStatus.
        :type workload_count_by_spod: int
        """
        self._workload_count_by_spod = workload_count_by_spod

    @property
    def fragment_cards(self):
        r"""Gets the fragment_cards of this NodeStatus.

        碎片NPU/GPU卡数，节点上使用部分NPU/GPU卡，剩余未使用的卡计入碎片卡数，节点未被使用NPU/GPU的情况不计入碎片卡数。

        :return: The fragment_cards of this NodeStatus.
        :rtype: str
        """
        return self._fragment_cards

    @fragment_cards.setter
    def fragment_cards(self, fragment_cards):
        r"""Sets the fragment_cards of this NodeStatus.

        碎片NPU/GPU卡数，节点上使用部分NPU/GPU卡，剩余未使用的卡计入碎片卡数，节点未被使用NPU/GPU的情况不计入碎片卡数。

        :param fragment_cards: The fragment_cards of this NodeStatus.
        :type fragment_cards: str
        """
        self._fragment_cards = fragment_cards

    @property
    def fragment_cards_by_batch(self):
        r"""Gets the fragment_cards_by_batch of this NodeStatus.

        同一批次超节点内节点碎片总和。

        :return: The fragment_cards_by_batch of this NodeStatus.
        :rtype: str
        """
        return self._fragment_cards_by_batch

    @fragment_cards_by_batch.setter
    def fragment_cards_by_batch(self, fragment_cards_by_batch):
        r"""Sets the fragment_cards_by_batch of this NodeStatus.

        同一批次超节点内节点碎片总和。

        :param fragment_cards_by_batch: The fragment_cards_by_batch of this NodeStatus.
        :type fragment_cards_by_batch: str
        """
        self._fragment_cards_by_batch = fragment_cards_by_batch

    @property
    def fragment_cards_by_spod(self):
        r"""Gets the fragment_cards_by_spod of this NodeStatus.

        同一批次超节点内同一Slice内节点碎片总和。

        :return: The fragment_cards_by_spod of this NodeStatus.
        :rtype: str
        """
        return self._fragment_cards_by_spod

    @fragment_cards_by_spod.setter
    def fragment_cards_by_spod(self, fragment_cards_by_spod):
        r"""Sets the fragment_cards_by_spod of this NodeStatus.

        同一批次超节点内同一Slice内节点碎片总和。

        :param fragment_cards_by_spod: The fragment_cards_by_spod of this NodeStatus.
        :type fragment_cards_by_spod: str
        """
        self._fragment_cards_by_spod = fragment_cards_by_spod

    @property
    def plugins(self):
        r"""Gets the plugins of this NodeStatus.

        **参数解释**：节点上的插件状态信息。

        :return: The plugins of this NodeStatus.
        :rtype: list[:class:`huaweicloudsdkmodelarts.v1.NodePluginCondition`]
        """
        return self._plugins

    @plugins.setter
    def plugins(self, plugins):
        r"""Sets the plugins of this NodeStatus.

        **参数解释**：节点上的插件状态信息。

        :param plugins: The plugins of this NodeStatus.
        :type plugins: list[:class:`huaweicloudsdkmodelarts.v1.NodePluginCondition`]
        """
        self._plugins = plugins

    @property
    def driver(self):
        r"""Gets the driver of this NodeStatus.

        :return: The driver of this NodeStatus.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.NodeDriverStatus`
        """
        return self._driver

    @driver.setter
    def driver(self, driver):
        r"""Sets the driver of this NodeStatus.

        :param driver: The driver of this NodeStatus.
        :type driver: :class:`huaweicloudsdkmodelarts.v1.NodeDriverStatus`
        """
        self._driver = driver

    @property
    def os(self):
        r"""Gets the os of this NodeStatus.

        :return: The os of this NodeStatus.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.Osvo`
        """
        return self._os

    @os.setter
    def os(self, os):
        r"""Sets the os of this NodeStatus.

        :param os: The os of this NodeStatus.
        :type os: :class:`huaweicloudsdkmodelarts.v1.Osvo`
        """
        self._os = os

    @property
    def taints(self):
        r"""Gets the taints of this NodeStatus.

        **参数解释**：节点上存在的污点。

        :return: The taints of this NodeStatus.
        :rtype: list[:class:`huaweicloudsdkmodelarts.v1.Taint`]
        """
        return self._taints

    @taints.setter
    def taints(self, taints):
        r"""Sets the taints of this NodeStatus.

        **参数解释**：节点上存在的污点。

        :param taints: The taints of this NodeStatus.
        :type taints: list[:class:`huaweicloudsdkmodelarts.v1.Taint`]
        """
        self._taints = taints

    @property
    def root_volume(self):
        r"""Gets the root_volume of this NodeStatus.

        :return: The root_volume of this NodeStatus.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.VolumeVO`
        """
        return self._root_volume

    @root_volume.setter
    def root_volume(self, root_volume):
        r"""Sets the root_volume of this NodeStatus.

        :param root_volume: The root_volume of this NodeStatus.
        :type root_volume: :class:`huaweicloudsdkmodelarts.v1.VolumeVO`
        """
        self._root_volume = root_volume

    @property
    def data_volumes(self):
        r"""Gets the data_volumes of this NodeStatus.

        **参数解释**：节点上挂载的数据盘。

        :return: The data_volumes of this NodeStatus.
        :rtype: list[:class:`huaweicloudsdkmodelarts.v1.VolumeVO`]
        """
        return self._data_volumes

    @data_volumes.setter
    def data_volumes(self, data_volumes):
        r"""Sets the data_volumes of this NodeStatus.

        **参数解释**：节点上挂载的数据盘。

        :param data_volumes: The data_volumes of this NodeStatus.
        :type data_volumes: list[:class:`huaweicloudsdkmodelarts.v1.VolumeVO`]
        """
        self._data_volumes = data_volumes

    @property
    def unschedulable(self):
        r"""Gets the unschedulable of this NodeStatus.

        **参数解释**：节点被调度开关，用于控制是否接受新作业调度。 **取值范围**：可选值如下： - False：默认值，节点可正常调度。 - True：节点不可调度。

        :return: The unschedulable of this NodeStatus.
        :rtype: bool
        """
        return self._unschedulable

    @unschedulable.setter
    def unschedulable(self, unschedulable):
        r"""Sets the unschedulable of this NodeStatus.

        **参数解释**：节点被调度开关，用于控制是否接受新作业调度。 **取值范围**：可选值如下： - False：默认值，节点可正常调度。 - True：节点不可调度。

        :param unschedulable: The unschedulable of this NodeStatus.
        :type unschedulable: bool
        """
        self._unschedulable = unschedulable

    @property
    def faults(self):
        r"""Gets the faults of this NodeStatus.

        **参数解释**：节点故障信息

        :return: The faults of this NodeStatus.
        :rtype: list[:class:`huaweicloudsdkmodelarts.v1.NodeFault`]
        """
        return self._faults

    @faults.setter
    def faults(self, faults):
        r"""Sets the faults of this NodeStatus.

        **参数解释**：节点故障信息

        :param faults: The faults of this NodeStatus.
        :type faults: list[:class:`huaweicloudsdkmodelarts.v1.NodeFault`]
        """
        self._faults = faults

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
        if not isinstance(other, NodeStatus):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
