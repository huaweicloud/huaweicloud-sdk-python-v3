# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ResourceFlavorSpec:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'type': 'str',
        'cpu_arch': 'str',
        'cpu': 'str',
        'memory': 'str',
        'gpu': 'ResourceFlavorXpu',
        'npu': 'ResourceFlavorXpu',
        'data_volume': 'list[ResourceFlavorSpecDataVolume]',
        'billing_modes': 'list[int]',
        'billing_code': 'str',
        'job_flavors': 'list[str]',
        'data_volumes': 'list[DataVolumeItem]',
        'root_volume': 'RootVolume',
        'node_config_template': 'str',
        'creating_steps': 'list[FlavorCreatingStepVO]',
        'flavor_boot_type': 'str',
        'local_disk_detail': 'str',
        'attachable_quantity': 'AttachableQuantityVO'
    }

    attribute_map = {
        'type': 'type',
        'cpu_arch': 'cpuArch',
        'cpu': 'cpu',
        'memory': 'memory',
        'gpu': 'gpu',
        'npu': 'npu',
        'data_volume': 'dataVolume',
        'billing_modes': 'billingModes',
        'billing_code': 'billingCode',
        'job_flavors': 'jobFlavors',
        'data_volumes': 'dataVolumes',
        'root_volume': 'rootVolume',
        'node_config_template': 'nodeConfigTemplate',
        'creating_steps': 'creatingSteps',
        'flavor_boot_type': 'flavorBootType',
        'local_disk_detail': 'localDiskDetail',
        'attachable_quantity': 'attachableQuantity'
    }

    def __init__(self, type=None, cpu_arch=None, cpu=None, memory=None, gpu=None, npu=None, data_volume=None, billing_modes=None, billing_code=None, job_flavors=None, data_volumes=None, root_volume=None, node_config_template=None, creating_steps=None, flavor_boot_type=None, local_disk_detail=None, attachable_quantity=None):
        r"""ResourceFlavorSpec

        The model defined in huaweicloud sdk

        :param type: **参数解释**：资源规格类型。 **取值范围**：可选值如下： - Dedicate：物理资源规格。物理资源规格可以创建节点资源。 [- Logical：逻辑资源规格。](tag:hcso)
        :type type: str
        :param cpu_arch: **参数解释**：资源规格实例的计算架构。 **取值范围**：可选值如下： - x86：x86架构。 - arm64：ARM架构。
        :type cpu_arch: str
        :param cpu: **参数解释**：资源规格实例的CPU核心数量。 **取值范围**：不涉及。
        :type cpu: str
        :param memory: **参数解释**：资源规格实例的内存大小。以Gi为单位。 **取值范围**：不涉及。
        :type memory: str
        :param gpu: 
        :type gpu: :class:`huaweicloudsdkmodelarts.v1.ResourceFlavorXpu`
        :param npu: 
        :type npu: :class:`huaweicloudsdkmodelarts.v1.ResourceFlavorXpu`
        :param data_volume: **参数解释**：资源规格实例的存储资源信息。
        :type data_volume: list[:class:`huaweicloudsdkmodelarts.v1.ResourceFlavorSpecDataVolume`]
        :param billing_modes: **参数解释**：资源规格支持的计费模式。
        :type billing_modes: list[int]
        :param billing_code: **参数解释**：资源规格计费码。 **取值范围**：不涉及。
        :type billing_code: str
        :param job_flavors: **参数解释**：资源规格支持的作业类型列表。
        :type job_flavors: list[str]
        :param data_volumes: **参数解释**：规格内置的数据盘列表。
        :type data_volumes: list[:class:`huaweicloudsdkmodelarts.v1.DataVolumeItem`]
        :param root_volume: 
        :type root_volume: :class:`huaweicloudsdkmodelarts.v1.RootVolume`
        :param node_config_template: **参数解释**：资源规格使用的节点配置模板。 **取值范围**：不涉及。
        :type node_config_template: str
        :param creating_steps: **参数解释**：资源规格支持按步长创建节点的信息。
        :type creating_steps: list[:class:`huaweicloudsdkmodelarts.v1.FlavorCreatingStepVO`]
        :param flavor_boot_type: **参数解释**：裸金属服务器启动源。 **取值范围**：枚举值如下： - LocalDisk：本地盘 - Volume：云硬盘（快速发放）
        :type flavor_boot_type: str
        :param local_disk_detail: **参数解释**：磁盘物理规格描述信息。 **取值范围**：不涉及。
        :type local_disk_detail: str
        :param attachable_quantity: 
        :type attachable_quantity: :class:`huaweicloudsdkmodelarts.v1.AttachableQuantityVO`
        """
        
        

        self._type = None
        self._cpu_arch = None
        self._cpu = None
        self._memory = None
        self._gpu = None
        self._npu = None
        self._data_volume = None
        self._billing_modes = None
        self._billing_code = None
        self._job_flavors = None
        self._data_volumes = None
        self._root_volume = None
        self._node_config_template = None
        self._creating_steps = None
        self._flavor_boot_type = None
        self._local_disk_detail = None
        self._attachable_quantity = None
        self.discriminator = None

        if type is not None:
            self.type = type
        if cpu_arch is not None:
            self.cpu_arch = cpu_arch
        if cpu is not None:
            self.cpu = cpu
        if memory is not None:
            self.memory = memory
        if gpu is not None:
            self.gpu = gpu
        if npu is not None:
            self.npu = npu
        if data_volume is not None:
            self.data_volume = data_volume
        if billing_modes is not None:
            self.billing_modes = billing_modes
        if billing_code is not None:
            self.billing_code = billing_code
        if job_flavors is not None:
            self.job_flavors = job_flavors
        if data_volumes is not None:
            self.data_volumes = data_volumes
        if root_volume is not None:
            self.root_volume = root_volume
        if node_config_template is not None:
            self.node_config_template = node_config_template
        if creating_steps is not None:
            self.creating_steps = creating_steps
        if flavor_boot_type is not None:
            self.flavor_boot_type = flavor_boot_type
        if local_disk_detail is not None:
            self.local_disk_detail = local_disk_detail
        if attachable_quantity is not None:
            self.attachable_quantity = attachable_quantity

    @property
    def type(self):
        r"""Gets the type of this ResourceFlavorSpec.

        **参数解释**：资源规格类型。 **取值范围**：可选值如下： - Dedicate：物理资源规格。物理资源规格可以创建节点资源。 [- Logical：逻辑资源规格。](tag:hcso)

        :return: The type of this ResourceFlavorSpec.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this ResourceFlavorSpec.

        **参数解释**：资源规格类型。 **取值范围**：可选值如下： - Dedicate：物理资源规格。物理资源规格可以创建节点资源。 [- Logical：逻辑资源规格。](tag:hcso)

        :param type: The type of this ResourceFlavorSpec.
        :type type: str
        """
        self._type = type

    @property
    def cpu_arch(self):
        r"""Gets the cpu_arch of this ResourceFlavorSpec.

        **参数解释**：资源规格实例的计算架构。 **取值范围**：可选值如下： - x86：x86架构。 - arm64：ARM架构。

        :return: The cpu_arch of this ResourceFlavorSpec.
        :rtype: str
        """
        return self._cpu_arch

    @cpu_arch.setter
    def cpu_arch(self, cpu_arch):
        r"""Sets the cpu_arch of this ResourceFlavorSpec.

        **参数解释**：资源规格实例的计算架构。 **取值范围**：可选值如下： - x86：x86架构。 - arm64：ARM架构。

        :param cpu_arch: The cpu_arch of this ResourceFlavorSpec.
        :type cpu_arch: str
        """
        self._cpu_arch = cpu_arch

    @property
    def cpu(self):
        r"""Gets the cpu of this ResourceFlavorSpec.

        **参数解释**：资源规格实例的CPU核心数量。 **取值范围**：不涉及。

        :return: The cpu of this ResourceFlavorSpec.
        :rtype: str
        """
        return self._cpu

    @cpu.setter
    def cpu(self, cpu):
        r"""Sets the cpu of this ResourceFlavorSpec.

        **参数解释**：资源规格实例的CPU核心数量。 **取值范围**：不涉及。

        :param cpu: The cpu of this ResourceFlavorSpec.
        :type cpu: str
        """
        self._cpu = cpu

    @property
    def memory(self):
        r"""Gets the memory of this ResourceFlavorSpec.

        **参数解释**：资源规格实例的内存大小。以Gi为单位。 **取值范围**：不涉及。

        :return: The memory of this ResourceFlavorSpec.
        :rtype: str
        """
        return self._memory

    @memory.setter
    def memory(self, memory):
        r"""Sets the memory of this ResourceFlavorSpec.

        **参数解释**：资源规格实例的内存大小。以Gi为单位。 **取值范围**：不涉及。

        :param memory: The memory of this ResourceFlavorSpec.
        :type memory: str
        """
        self._memory = memory

    @property
    def gpu(self):
        r"""Gets the gpu of this ResourceFlavorSpec.

        :return: The gpu of this ResourceFlavorSpec.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.ResourceFlavorXpu`
        """
        return self._gpu

    @gpu.setter
    def gpu(self, gpu):
        r"""Sets the gpu of this ResourceFlavorSpec.

        :param gpu: The gpu of this ResourceFlavorSpec.
        :type gpu: :class:`huaweicloudsdkmodelarts.v1.ResourceFlavorXpu`
        """
        self._gpu = gpu

    @property
    def npu(self):
        r"""Gets the npu of this ResourceFlavorSpec.

        :return: The npu of this ResourceFlavorSpec.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.ResourceFlavorXpu`
        """
        return self._npu

    @npu.setter
    def npu(self, npu):
        r"""Sets the npu of this ResourceFlavorSpec.

        :param npu: The npu of this ResourceFlavorSpec.
        :type npu: :class:`huaweicloudsdkmodelarts.v1.ResourceFlavorXpu`
        """
        self._npu = npu

    @property
    def data_volume(self):
        r"""Gets the data_volume of this ResourceFlavorSpec.

        **参数解释**：资源规格实例的存储资源信息。

        :return: The data_volume of this ResourceFlavorSpec.
        :rtype: list[:class:`huaweicloudsdkmodelarts.v1.ResourceFlavorSpecDataVolume`]
        """
        return self._data_volume

    @data_volume.setter
    def data_volume(self, data_volume):
        r"""Sets the data_volume of this ResourceFlavorSpec.

        **参数解释**：资源规格实例的存储资源信息。

        :param data_volume: The data_volume of this ResourceFlavorSpec.
        :type data_volume: list[:class:`huaweicloudsdkmodelarts.v1.ResourceFlavorSpecDataVolume`]
        """
        self._data_volume = data_volume

    @property
    def billing_modes(self):
        r"""Gets the billing_modes of this ResourceFlavorSpec.

        **参数解释**：资源规格支持的计费模式。

        :return: The billing_modes of this ResourceFlavorSpec.
        :rtype: list[int]
        """
        return self._billing_modes

    @billing_modes.setter
    def billing_modes(self, billing_modes):
        r"""Sets the billing_modes of this ResourceFlavorSpec.

        **参数解释**：资源规格支持的计费模式。

        :param billing_modes: The billing_modes of this ResourceFlavorSpec.
        :type billing_modes: list[int]
        """
        self._billing_modes = billing_modes

    @property
    def billing_code(self):
        r"""Gets the billing_code of this ResourceFlavorSpec.

        **参数解释**：资源规格计费码。 **取值范围**：不涉及。

        :return: The billing_code of this ResourceFlavorSpec.
        :rtype: str
        """
        return self._billing_code

    @billing_code.setter
    def billing_code(self, billing_code):
        r"""Sets the billing_code of this ResourceFlavorSpec.

        **参数解释**：资源规格计费码。 **取值范围**：不涉及。

        :param billing_code: The billing_code of this ResourceFlavorSpec.
        :type billing_code: str
        """
        self._billing_code = billing_code

    @property
    def job_flavors(self):
        r"""Gets the job_flavors of this ResourceFlavorSpec.

        **参数解释**：资源规格支持的作业类型列表。

        :return: The job_flavors of this ResourceFlavorSpec.
        :rtype: list[str]
        """
        return self._job_flavors

    @job_flavors.setter
    def job_flavors(self, job_flavors):
        r"""Sets the job_flavors of this ResourceFlavorSpec.

        **参数解释**：资源规格支持的作业类型列表。

        :param job_flavors: The job_flavors of this ResourceFlavorSpec.
        :type job_flavors: list[str]
        """
        self._job_flavors = job_flavors

    @property
    def data_volumes(self):
        r"""Gets the data_volumes of this ResourceFlavorSpec.

        **参数解释**：规格内置的数据盘列表。

        :return: The data_volumes of this ResourceFlavorSpec.
        :rtype: list[:class:`huaweicloudsdkmodelarts.v1.DataVolumeItem`]
        """
        return self._data_volumes

    @data_volumes.setter
    def data_volumes(self, data_volumes):
        r"""Sets the data_volumes of this ResourceFlavorSpec.

        **参数解释**：规格内置的数据盘列表。

        :param data_volumes: The data_volumes of this ResourceFlavorSpec.
        :type data_volumes: list[:class:`huaweicloudsdkmodelarts.v1.DataVolumeItem`]
        """
        self._data_volumes = data_volumes

    @property
    def root_volume(self):
        r"""Gets the root_volume of this ResourceFlavorSpec.

        :return: The root_volume of this ResourceFlavorSpec.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.RootVolume`
        """
        return self._root_volume

    @root_volume.setter
    def root_volume(self, root_volume):
        r"""Sets the root_volume of this ResourceFlavorSpec.

        :param root_volume: The root_volume of this ResourceFlavorSpec.
        :type root_volume: :class:`huaweicloudsdkmodelarts.v1.RootVolume`
        """
        self._root_volume = root_volume

    @property
    def node_config_template(self):
        r"""Gets the node_config_template of this ResourceFlavorSpec.

        **参数解释**：资源规格使用的节点配置模板。 **取值范围**：不涉及。

        :return: The node_config_template of this ResourceFlavorSpec.
        :rtype: str
        """
        return self._node_config_template

    @node_config_template.setter
    def node_config_template(self, node_config_template):
        r"""Sets the node_config_template of this ResourceFlavorSpec.

        **参数解释**：资源规格使用的节点配置模板。 **取值范围**：不涉及。

        :param node_config_template: The node_config_template of this ResourceFlavorSpec.
        :type node_config_template: str
        """
        self._node_config_template = node_config_template

    @property
    def creating_steps(self):
        r"""Gets the creating_steps of this ResourceFlavorSpec.

        **参数解释**：资源规格支持按步长创建节点的信息。

        :return: The creating_steps of this ResourceFlavorSpec.
        :rtype: list[:class:`huaweicloudsdkmodelarts.v1.FlavorCreatingStepVO`]
        """
        return self._creating_steps

    @creating_steps.setter
    def creating_steps(self, creating_steps):
        r"""Sets the creating_steps of this ResourceFlavorSpec.

        **参数解释**：资源规格支持按步长创建节点的信息。

        :param creating_steps: The creating_steps of this ResourceFlavorSpec.
        :type creating_steps: list[:class:`huaweicloudsdkmodelarts.v1.FlavorCreatingStepVO`]
        """
        self._creating_steps = creating_steps

    @property
    def flavor_boot_type(self):
        r"""Gets the flavor_boot_type of this ResourceFlavorSpec.

        **参数解释**：裸金属服务器启动源。 **取值范围**：枚举值如下： - LocalDisk：本地盘 - Volume：云硬盘（快速发放）

        :return: The flavor_boot_type of this ResourceFlavorSpec.
        :rtype: str
        """
        return self._flavor_boot_type

    @flavor_boot_type.setter
    def flavor_boot_type(self, flavor_boot_type):
        r"""Sets the flavor_boot_type of this ResourceFlavorSpec.

        **参数解释**：裸金属服务器启动源。 **取值范围**：枚举值如下： - LocalDisk：本地盘 - Volume：云硬盘（快速发放）

        :param flavor_boot_type: The flavor_boot_type of this ResourceFlavorSpec.
        :type flavor_boot_type: str
        """
        self._flavor_boot_type = flavor_boot_type

    @property
    def local_disk_detail(self):
        r"""Gets the local_disk_detail of this ResourceFlavorSpec.

        **参数解释**：磁盘物理规格描述信息。 **取值范围**：不涉及。

        :return: The local_disk_detail of this ResourceFlavorSpec.
        :rtype: str
        """
        return self._local_disk_detail

    @local_disk_detail.setter
    def local_disk_detail(self, local_disk_detail):
        r"""Sets the local_disk_detail of this ResourceFlavorSpec.

        **参数解释**：磁盘物理规格描述信息。 **取值范围**：不涉及。

        :param local_disk_detail: The local_disk_detail of this ResourceFlavorSpec.
        :type local_disk_detail: str
        """
        self._local_disk_detail = local_disk_detail

    @property
    def attachable_quantity(self):
        r"""Gets the attachable_quantity of this ResourceFlavorSpec.

        :return: The attachable_quantity of this ResourceFlavorSpec.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.AttachableQuantityVO`
        """
        return self._attachable_quantity

    @attachable_quantity.setter
    def attachable_quantity(self, attachable_quantity):
        r"""Sets the attachable_quantity of this ResourceFlavorSpec.

        :param attachable_quantity: The attachable_quantity of this ResourceFlavorSpec.
        :type attachable_quantity: :class:`huaweicloudsdkmodelarts.v1.AttachableQuantityVO`
        """
        self._attachable_quantity = attachable_quantity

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
        if not isinstance(other, ResourceFlavorSpec):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
